"""Core logic for fetching pipeline job traces and extracting reports URLs."""

import re
from datetime import datetime, timedelta, timezone

from pipeline_value_finder.config.config import load_settings
from pipeline_value_finder.gitlab.gitlab_login import GitLabClient


def initialize_gitlab_client(settings: dict):
    """Initialize and return GitLab project instance"""
    gitlab_url = settings["gitlab_url"]
    gitlab_token = settings["gitlab_token"]
    project_id = settings["project_id"]
    if not gitlab_url or not gitlab_token:
        raise RuntimeError("GitLab URL or token missing please set in the Menu -> Configure Settings")
    GitLabClient.initialize(gitlab_url, gitlab_token)
    gl = GitLabClient.get_instance()
    try:
        project = gl.projects.get(project_id)
    except Exception as e:
        raise RuntimeError(f"Failed to access GitLab project {project_id}: {e}") from e
    return project


def compute_timestamp(settings: dict):
    """Compute target timestamp for filtering pipelines"""
    time_offset_days = float(settings["time_offset_days"])
    time_offset_hours = int(settings["time_offset_hours"])
    now = datetime.now(timezone.utc)
    target_time = (now - timedelta(days=time_offset_days)).replace(hour=time_offset_hours, minute=0, second=0, microsecond=0)
    return target_time.isoformat()


def filter_pipelines(pipelines, filters):
    """Return pipelines whoes name contain all filter string"""
    return [p for p in pipelines if all(f in (p.name or "") for f in filters)]


def extract_job_trace_urls(job_items, project, job_name, search_text):
    """Extract specific text from job traces"""
    results = []
    for job_item in job_items:
        job = project.jobs.get(job_item.id)
        if job_name not in job.name:
            continue
        try:
            trace_bytes = job.trace()
        except Exception as e:
            raise RuntimeError(f"Cannot fetch trace for job: {job_item.id}: {e}") from e

        trace_text = trace_bytes.decode("utf-8") if isinstance(trace_bytes, bytes) else trace_bytes

        pattern = rf"{re.escape(search_text)}\s*(\S+)"
        match = re.search(pattern, trace_text)

        if match:
            results.append(match.group(1))
    return results


def get_uploaded_report_url(pipeline_name_to_filter: list[str]) -> list[str]:
    """
    Search GitLab pipeline and extract the jira uploaded url from job trace logs.

    Args:
        pipeline_name_to_filter (str): Pipeline ids to filter

    Returns:
        list[str]: All found jira id in the trace logs for all pipeline.
    """
    if not pipeline_name_to_filter:
        raise ValueError("Pipeline filter list can not be empty")

    settings = load_settings()
    search_text = settings["search_text"]
    job_name = settings["job_name"]

    project = initialize_gitlab_client(settings)

    timestamp = compute_timestamp(settings)
    try:
        pipelines = project.pipelines.list(created_after=timestamp, all=True)
    except Exception as e:
        raise RuntimeError(f"Error fetching pipelines: {e}") from e

    results = []
    filtered_pipelines = filter_pipelines(pipelines, pipeline_name_to_filter)

    for p in filtered_pipelines:
        jobs = p.jobs.list(all=True)
        results.extend(extract_job_trace_urls(jobs, project, job_name, search_text))

    return results
