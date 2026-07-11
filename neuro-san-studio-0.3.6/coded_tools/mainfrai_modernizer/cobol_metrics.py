import asyncio
import json
import logging
import re
from typing import Any, Dict

from neuro_san.interfaces.coded_tool import CodedTool

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


class CobolMetrics(CodedTool):
    """A CodedTool that extracts objective COBOL metrics from source text."""

    def invoke(self, args: Dict[str, Any], sly_data: Dict[str, Any]) -> Dict[str, Any]:
        source = args.get("source", "")
        if not isinstance(source, str) or not source.strip():
            logger.error("CobolMetrics invoked without source")
            return {"error": "Missing COBOL source. Provide the raw COBOL/JCL source text."}

        lines = source.splitlines()
        normalized = source.upper()

        total_lines = len(lines)
        goto_count = len(re.findall(r"\bGO[\s-]*TO\b|\bGOTO\b", normalized))
        perform_count = len(re.findall(r"\bPERFORM\b", normalized))
        comp3_count = len(re.findall(r"\bCOMP-3\b", normalized))
        call_count = len(re.findall(r"\bCALL\b", normalized))
        exec_sql_present = bool(re.search(r"\bEXEC\s+SQL\b", normalized))

        result = {
            "total_lines": total_lines,
            "goto_count": goto_count,
            "perform_count": perform_count,
            "comp3_count": comp3_count,
            "call_count": call_count,
            "exec_sql_present": exec_sql_present,
        }

        logger.info("CobolMetrics result: %s", result)
        return result

    async def async_invoke(self, args: Dict[str, Any], sly_data: Dict[str, Any]) -> Dict[str, Any]:
        return await asyncio.to_thread(self.invoke, args, sly_data)
