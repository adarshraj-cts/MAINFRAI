"""Local stub for `neuro_san.interfaces.coded_tool`.

This file provides a minimal `CodedTool` class so editor imports resolve
while the real `neuro-san` package is installed in the virtual environment.
Remove this stub once `neuro-san` is installed.
"""

from typing import Any, Dict


class CodedTool:
    """Minimal CodedTool stub used for editor/runtime until dependency is installed."""

    def invoke(self, args: Dict[str, Any], sly_data: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError("CodedTool.invoke must be provided by the real package")

    async def async_invoke(self, args: Dict[str, Any], sly_data: Dict[str, Any]) -> Dict[str, Any]:
        raise NotImplementedError("CodedTool.async_invoke must be provided by the real package")
