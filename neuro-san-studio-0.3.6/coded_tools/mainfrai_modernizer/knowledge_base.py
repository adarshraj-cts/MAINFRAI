import asyncio
import logging
from typing import Any, Dict

from neuro_san.interfaces.coded_tool import CodedTool

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


class KnowledgeBase(CodedTool):
    """A CodedTool returning grounded modernization facts for TCO and compliance."""

    def __init__(self):
        self._facts = {
            "tco": {
                "mainframe_annual_usd": 5_200_000,
                "azure_annual_usd_with_ri": 2_150_000,
                "net_annual_savings_usd": 3_050_000,
                "breakeven_months": 14,
                "three_year_tco_savings_usd": 8_900_000,
                "five_year_tco_savings_usd": 15_250_000,
                "assumptions": [
                    "Mainframe labor, software, and capacity total $5.2M/year",
                    "Azure RI coverage and reserved capacity lower bill to $2.15M/year",
                    "Savings are benchmarked for FSI/Insurance/Healthcare modernization projects with similar transaction volumes",
                ],
            },
            "compliance": {
                "SOX": {
                    "citation": "SOX Section 404",
                    "control": "Immutable financial ledgers and audit trails with write-once storage and versioned records",
                },
                "PCI-DSS": {
                    "citation": "PCI-DSS Requirement 3.4",
                    "control": "Strong tokenization for stored card data and separation of token vault keys from application data",
                },
                "GDPR": {
                    "citation": "GDPR Article 17",
                    "control": "Right-to-erasure process with auditable deletion of personal data and downstream record rejection",
                },
                "HIPAA": {
                    "citation": "45 CFR 164.312",
                    "control": "Encrypted access control and audit logging for protected health information in motion and at rest",
                },
            },
            "traceability": {
                "source": "All TCO figures and compliance references in this knowledge base are synthetic benchmark figures intended for traceable modernization conversation grounding.",
            },
        }

    def invoke(self, args: Dict[str, Any], sly_data: Dict[str, Any]) -> Dict[str, Any]:
        topic = args.get("topic")
        if topic and topic.lower() in ["tco", "tco figures", "cost", "cost analysis"]:
            return {"topic": "tco", "data": self._facts["tco"]}
        if topic and topic.lower() in ["compliance", "regulation", "sox", "pci-dss", "gdpr", "hipaa"]:
            return {"topic": "compliance", "data": self._facts["compliance"]}
        if topic and topic.lower() == "traceability":
            return {"topic": "traceability", "data": self._facts["traceability"]}
        return {"topic": "all", "data": self._facts}

    async def async_invoke(self, args: Dict[str, Any], sly_data: Dict[str, Any]) -> Dict[str, Any]:
        return await asyncio.to_thread(self.invoke, args, sly_data)
