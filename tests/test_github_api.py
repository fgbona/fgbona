"""Private counts: public total + what each extra token can see in private repos."""

from generator.github_api import GitHubAPI


def _api(monkeypatch, tokens, search, private_repos):
    monkeypatch.setenv("PROFILE_TOKENS", tokens)
    api = GitHubAPI("someone", token="base")
    monkeypatch.setattr(
        api, "_fetch_stats_graphql",
        lambda: {"commits": 10, "stars": 2, "prs": 444, "issues": 50, "repos": 16},
    )

    def fake_search(query, headers=None):
        who = headers["Authorization"].split()[-1] if headers else "base"
        kind = "issue" if "type:issue" in query else "pr"
        scope = "private" if "is:private" in query else "public"
        return search[(who, kind, scope)]

    monkeypatch.setattr(api, "_search_count", fake_search)
    monkeypatch.setattr(
        api, "_private_repo_count",
        lambda headers: private_repos[headers["Authorization"].split()[-1]],
    )
    return api


def test_sums_private_counts_from_each_extra_token(monkeypatch):
    search = {
        ("base", "issue", "public"): 52, ("base", "pr", "public"): 447,
        ("personal", "issue", "private"): 7, ("personal", "pr", "private"): 46,
        ("org", "issue", "private"): 378, ("org", "pr", "private"): 1000,
    }
    api = _api(monkeypatch, "personal, org", search, {"personal": 3, "org": 0})
    stats = api.fetch_stats()
    assert stats["issues"] == 52 + 7 + 378
    assert stats["prs"] == 447 + 46 + 1000
    assert stats["repos"] == 16 + 3
    assert stats["commits"] == 10 and stats["stars"] == 2


def test_failed_lookups_never_lower_the_known_numbers(monkeypatch):
    search = {(w, k, s): 0 for w in ("base", "bad") for k in ("issue", "pr") for s in ("public", "private")}
    api = _api(monkeypatch, "bad", search, {"bad": 0})
    assert api.fetch_stats() == {"commits": 10, "stars": 2, "prs": 444, "issues": 50, "repos": 16}


def test_without_extra_tokens_nothing_changes(monkeypatch):
    monkeypatch.delenv("PROFILE_TOKENS", raising=False)
    api = GitHubAPI("someone", token="base")
    monkeypatch.setattr(api, "_fetch_stats_graphql", lambda: {"issues": 50})
    assert api.fetch_stats() == {"issues": 50}
