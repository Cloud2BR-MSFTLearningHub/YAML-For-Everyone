"""A small example application for the GitHub Actions lab."""


def count_topics(topics: list[str]) -> int:
    """Return the number of topics in a learning plan."""
    return len(topics)


if __name__ == "__main__":
    print(f"Topics: {count_topics(['YAML', 'GitHub Actions'])}")
