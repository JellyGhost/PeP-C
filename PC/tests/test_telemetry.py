from src.telemetry import get_cpu_usage
from unittest.mock import patch 

def test_get_cpu_usage():
    with patch("src.telemetry.psutil.cpu_percent", return_value=3.14) as mock_cpu:
        result = get_cpu_usage()

        assert result == 3.14
        mock_cpu.assert_called_once_with(interval=1)

def test_get_cpu_with_custom_interval():
    with patch("src.telemetry.psutil.cpu_percent", return_value=3.14) as mock_cpu:
            result = get_cpu_usage(interval=2)

            assert result == 3.14
            mock_cpu.assert_called_once_with(interval=2)
