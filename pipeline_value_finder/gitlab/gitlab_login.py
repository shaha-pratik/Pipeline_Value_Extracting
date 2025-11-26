"""Module to handle GitLab configuration and authentication"""

import logging

import gitlab
from gitlab.exceptions import GitlabError


class GitLabClient:
    """GitLab API client wrapper."""

    _gitlab_client = None
    logging.basicConfig(level=logging.INFO)
    _logger = logging.getLogger("GitLabClient")

    @classmethod
    def initialize(cls, gitlab_url: str, private_token: str):
        """Initialize singleton gitlab instance"""
        if cls._gitlab_client is None:
            try:
                gl = gitlab.Gitlab(url=gitlab_url, private_token=private_token)
                gl.auth()
                cls._gitlab_client = gl
                cls._logger.info("GitLab Client initialized successfully.")
            except GitlabError as e:
                raise RuntimeError(f"Failed to initialize GitLab client: {e}") from e
        else:
            cls._logger.info("GitLab client already initialized.")

    @classmethod
    def get_instance(cls):
        """Get the singleton instance of gitlabclient"""
        if cls._gitlab_client is None:
            raise RuntimeError("Gitlab client is not initialized. Call GitLabClient.initialize() first")
        return cls._gitlab_client
