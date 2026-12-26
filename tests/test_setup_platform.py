#!/usr/bin/env python3
"""
Tests for macOS platform detection and architecture-specific tool downloads
"""

from unittest.mock import MagicMock, patch

import pytest

from clouddojo.setup import SetupManager


def make_manager(os_name: str, machine: str) -> SetupManager:
    """Create a SetupManager with a simulated OS and CPU architecture."""
    with patch("clouddojo.setup.platform.system", return_value=os_name), \
         patch("clouddojo.setup.platform.machine", return_value=machine), \
         patch.object(SetupManager, "_detect_distro", return_value="ubuntu"):
        return SetupManager()


class TestPlatformDetection:
    """Test OS and architecture detection used for macOS support"""

    def test_macos_apple_silicon(self):
        manager = make_manager("Darwin", "arm64")

        assert manager.os_type == "darwin"
        assert manager.is_macos is True
        assert manager.is_apple_silicon is True
        assert manager._normalized_arch() == "arm64"
        assert manager._download_platform() == ("darwin", "arm64")

    def test_macos_intel(self):
        manager = make_manager("Darwin", "x86_64")

        assert manager.os_type == "darwin"
        assert manager.is_macos is True
        assert manager.is_apple_silicon is False
        assert manager._normalized_arch() == "amd64"
        assert manager._download_platform() == ("darwin", "amd64")

    def test_linux_x86_64(self):
        manager = make_manager("Linux", "x86_64")

        assert manager.is_macos is False
        assert manager.is_apple_silicon is False
        assert manager._download_platform() == ("linux", "amd64")

    def test_linux_arm64(self):
        manager = make_manager("Linux", "aarch64")

        assert manager.is_macos is False
        assert manager.is_apple_silicon is False
        assert manager._download_platform() == ("linux", "arm64")


class TestToolDownloads:
    """Test that kubectl and minikube download URLs match the host platform"""

    @pytest.mark.parametrize(
        "os_name,machine,expected_url",
        [
            ("Darwin", "arm64", "https://dl.k8s.io/release/v1.30.0/bin/darwin/arm64/kubectl"),
            ("Darwin", "x86_64", "https://dl.k8s.io/release/v1.30.0/bin/darwin/amd64/kubectl"),
            ("Linux", "x86_64", "https://dl.k8s.io/release/v1.30.0/bin/linux/amd64/kubectl"),
            ("Linux", "aarch64", "https://dl.k8s.io/release/v1.30.0/bin/linux/arm64/kubectl"),
        ],
    )
    def test_kubectl_download_url(self, os_name, machine, expected_url):
        manager = make_manager(os_name, machine)
        ok = MagicMock(returncode=0, stdout="v1.30.0\n")
        manager._run = MagicMock(return_value=ok)

        assert manager._install_kubectl_silent() is True

        commands = [c.args[0] for c in manager._run.call_args_list]
        assert ["curl", "-fLO", expected_url] in commands

    def test_kubectl_returns_false_when_download_fails(self):
        manager = make_manager("Darwin", "arm64")
        ok = MagicMock(returncode=0, stdout="v1.30.0\n")
        failed = MagicMock(returncode=22)
        manager._run = MagicMock(side_effect=[ok, failed])

        assert manager._install_kubectl_silent() is False
        assert manager._run.call_count == 2

    @pytest.mark.parametrize(
        "os_name,machine,expected_binary",
        [
            ("Darwin", "arm64", "minikube-darwin-arm64"),
            ("Darwin", "x86_64", "minikube-darwin-amd64"),
            ("Linux", "x86_64", "minikube-linux-amd64"),
            ("Linux", "aarch64", "minikube-linux-arm64"),
        ],
    )
    def test_minikube_download_url(self, os_name, machine, expected_binary):
        manager = make_manager(os_name, machine)
        manager._run = MagicMock(return_value=MagicMock(returncode=0))

        assert manager._install_minikube_silent() is True

        commands = [c.args[0] for c in manager._run.call_args_list]
        expected_url = f"https://storage.googleapis.com/minikube/releases/latest/{expected_binary}"
        assert ["curl", "-fLO", expected_url] in commands
        assert ["install", expected_binary, "/usr/local/bin/minikube"] in commands

    def test_minikube_returns_false_when_download_fails(self):
        manager = make_manager("Darwin", "arm64")
        manager._run = MagicMock(return_value=MagicMock(returncode=22))

        assert manager._install_minikube_silent() is False


class TestMacOSDockerInstall:
    """Test Docker Desktop installation behavior on macOS"""

    def test_brew_cask_docker_install_success(self):
        manager = make_manager("Darwin", "arm64")
        manager._run = MagicMock(return_value=MagicMock(returncode=0))

        with patch("clouddojo.setup.shutil.which", return_value="/opt/homebrew/bin/brew"):
            assert manager._install_docker_silent() is True

        manager._run.assert_called_once_with(["brew", "install", "--cask", "docker"])

    def test_brew_cask_docker_install_failure(self):
        manager = make_manager("Darwin", "x86_64")
        manager._run = MagicMock(return_value=MagicMock(returncode=1))

        with patch("clouddojo.setup.shutil.which", return_value="/usr/local/bin/brew"):
            assert manager._install_docker_silent() is False

    def test_missing_homebrew_returns_false_without_running_commands(self):
        manager = make_manager("Darwin", "arm64")
        manager._run = MagicMock()

        with patch("clouddojo.setup.shutil.which", return_value=None):
            assert manager._install_docker_silent() is False

        manager._run.assert_not_called()
