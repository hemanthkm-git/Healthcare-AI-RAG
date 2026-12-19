
import json
import logging
import uuid

from pathlib import Path
from datetime import datetime, timezone

LOG_PATH = Path("logs/agentic_runs.jsonl")

def get_logger():

    LOG_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    logger = logging.getLogger(
        "clinical_agentic_rag"
    )

    logger.setLevel(logging.INFO)

    logger.propagate = False

    if not logger.handlers:

        handler = logging.FileHandler(
            LOG_PATH,
            encoding="utf-8",
        )

        handler.setFormatter(
            logging.Formatter("%(message)s")
        )

        logger.addHandler(handler)

    return logger

def log_workflow(result):

    record = {
        "run_id": str(uuid.uuid4()),
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "workflow_status": result.get(
            "workflow_status"
        ),
        "evidence_grade": result.get(
            "evidence_grade"
        ),
        "grounded": result.get("grounded"),
        "retry_count": result.get("retry_count", 0),
        "retrieval_calls": result.get(
            "retrieval_call_count",
            0,
        ),
        "llm_calls": result.get(
            "llm_call_count",
            0,
        ),
        "latency_seconds": result.get(
            "total_latency_seconds",
            0,
        ),
        "input_tokens": result.get("input_tokens", 0),
        "output_tokens": result.get("output_tokens", 0),
        "llm_provider": result.get("llm_provider"),
    }

    get_logger().info(
        json.dumps(record)
    )

    return record