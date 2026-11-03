# Parallel workstreams (proposed — confirm assignments)

| Owner | Component | Branch | First delivery |
| --- | --- | --- | --- |
| Victor Olatunji | Python core, CLI, integration, report coordination | `feature/core` | Nov 6, 2026 |
| Peter Okeke | Numeric + word-with-digits generators, tests, benchmarks | `feature/numeric` | Nov 6, 2026 |
| Cerilo Yousif | Dictionary + length-aware two-/three-word generators, tests, benchmarks | `feature/dictionary` | Nov 6, 2026 |

**Shared contract:** Each strategy lazily yields lowercase/digit-only password candidates. The core engine owns hashing, comparison, and experiment logging. Review via pull requests.

**Report:** [Shared Google Doc](https://docs.google.com/document/d/1iOem-sWrVUP7DagyFfkhNxSMylsDKHlMnNuPYfwPGx4/edit).

## Milestone 1 (November 6, internal target)
- [x] Create private repository
- [x] Add baseline Python package, tests, and CI
- [ ] Invite teammates (GitHub usernames needed)
- [ ] Confirm individual branches work locally
- [ ] Verify instructor's user-1 control locally
- [ ] Record experiment measurements in the shared report

**Instructor submission deadline:** December 2, 2026.
