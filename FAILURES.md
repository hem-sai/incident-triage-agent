# Failures Log

One line per real bug you hit while coding. Not "I was confused" — an actual bug: code that ran wrong, crashed, or gave the wrong answer, and what specifically fixed it.

Target: 10+ entries by Wk12, at least 3 with real before/after numbers (latency, complexity, cost), spread across 5+ different areas (DSA, Python, AWS, RAG, auth, deploy, etc.) — not all the same mistake repeated.

**Format (one line each):**
`YYYY-MM-DD · P0/P1/P2/P3 · area · what broke → what fixed it`

Severity key:
- P0 = broke everything (nothing runs / total blocker)
- P1 = major (a core feature is broken or badly wrong)
- P2 = annoying (works but cost you real time, or produced a wrong-but-not-obvious result)
- P3 = minor (typo-tier, caught fast, barely cost time)

---

## Entries

<!-- Add new entries below this line, newest at the bottom. New day: add a `---` line + `### 📅 YYYY-MM-DD` heading. Same day: separate entries with `- - -`. -->

### 📅 2026-09-25

2026-09-25 · P1 · DSA-hashing · `sorted(dict)` sorts keys only and drops the counts, so my Valid Anagram check (comparing sorted key lists) passed cases it shouldn't have (e.g. "xx" vs "x") → switched to `sorted(dict.items())` to sort key-value pairs, then simplified further since Python dict equality already ignores order — `d1 == d2` alone was sufficient. Source: dsa/2026-09-25-valid-anagram-a1.md

---

### 📅 2026-09-26

2026-09-26 · P2 · DSA-hashing · Top K Frequent: misread "k" as a frequency threshold instead of "return the k most frequent elements", so first attempt filtered by freq >= k and returned wrong elements entirely → researched sorting a dict by value (`sorted(d.items(), key=lambda x: x[1])`), then sliced `[:k]` to get exactly the k most frequent. Source: dsa/2026-09-26-top_k_frequent_elements-a1.md

- - -

2026-09-26 · P2 · Python-fileio · Exercises 6/7 in files_directories_path_exercises.ipynb called `.mkdir()` on paths meant to be files (`a.txt`, `main.py`, etc.), creating directories instead of files — went undetected because the PASS check only matched filenames via `rglob`, not file type → redone 9/27 using `.touch()` for both exercises, all checks now PASS. Note: the `.is_file()` assertion was not added to the check cells, so the underlying test gap (rglob matches by name/pattern only, not type) is still there — low risk now since creation is correct, but worth adding if this notebook gets reused. Source: python/files_directories_path_exercises.ipynb

---

### 📅 2026-09-27

2026-09-27 · P2 · Python-fileio · Cleanup cell (`shutil.rmtree(sandbox)`) threw `PermissionError: [WinError 5] Access is denied` on `exercise_sandbox/mixed/a.txt` — same Windows file-lock issue that showed up in files_directories_path.ipynb's cleanup on 9/26 (noted then, never actually fixed). Root cause not yet diagnosed (likely a stale handle or AV/indexer lock on a just-created file) → not fixed yet; needs either an `onexc` handler that retries after `os.chmod(path, stat.S_IWRITE)`, or a short retry loop around `rmtree`. Recurring across two notebooks now — fix it once, reuse the fix. Source: python/files_directories_path/files_directories_path_exercises.ipynb

---

### 📅 2026-09-29

2026-09-29 · P3 · DSA-arrays · Product of Array Except Self retry: typo'd `len(nums)` as `lens(nums)` in the prefix loop — would throw `NameError: name 'lens' is not defined` on run → caught and fixed to `len(nums)`. Didn't affect the actual logic gap (still needed help on the postfix multiply step), but caught fast, worth logging so it doesn't repeat. Source: dsa/2026-09-29-Products of Array Except Self_r1.md

---

### 📅 2026-09-30

2026-09-30 · P2 · Python-fundamentals · Set ops drill (Ex.8): called `set(a, b)` on two lists → `TypeError: set() takes at most 1 argument`, then tried `a | b` directly on the raw lists → same `TypeError` again (operator doesn't work on list), repeating the mistake without diagnosing it → had to Google set operators; fixed by converting both to `set()` first, then `&`, `-`, `|`. Real gap: forgot union/intersection/difference operators only work on `set` objects, not `list`. Source: python/method_drills/2026-09-30-method_drill.ipynb

- - -

2026-09-30 · P2 · Python-fundamentals · zip→dict drill (Ex.10): declared `rr = {}` as the target dict but the loop wrote `d[x] = y` instead — `d` was a leftover variable from Ex.4 (mississippi counter) still alive in the kernel, so the line ran with no error and silently wrote the scores into the wrong dict; `rr` stayed empty the whole time. Wrong-but-no-crash result from reusing a variable name across cells in the same session — would have gone undetected without a manual review. Source: python/method_drills/2026-09-30-method_drill.ipynb

- - -

2026-09-30 · P3 · Python-slicing · Slicing drill (Ex.5): used `nums[:-3]` for "last 3 elements" (actually returns everything *except* the last 3) and `nums[::3]` for "every 2nd element from index 1" (actually every 3rd from the start) — both backwards vs. what was asked, fixed in later cells as `nums[-3:]` and `nums[1::2]` but not logged per the drill's own "Attempt 2 (fix)" rule. Source: python/method_drills/2026-09-30-method_drill.ipynb

- - -

2026-09-30 · P3 · Python-stdlib · Counter drill (Ex.9): typo'd `Counter.` with nothing after the dot → `SyntaxError`, then had to Google to recall `Counter(s).most_common(2)`. Source: python/method_drills/2026-09-30-method_drill.ipynb

---

### 📅 2026-10-01

2026-10-01 · P2 · Python-fundamentals · Set-ops drill (Ex.1-iii): used `aa | bb` (union) when the exercise asked for symmetric difference → wrong answer, not caught during the drill itself (caught on review). Real gap: `|`=union, `^`=symmetric difference — these were conflated. Fix: use `aa ^ bb`. Source: python/method_drills/2026-10-01-method_drill.ipynb

- - -

2026-10-01 · P2 · Python-slicing · Last-4-elements drill (Ex.4): compared `nums[-1:-5:-1]` (reversed order) against `nums[len(nums)-4:]` (forward order) as if they should "confirm the same result" — they don't, element order differs, mismatch went uncaught. Fix: for matching order use `nums[-4:]`, not `nums[-1:-5:-1]`. Source: python/method_drills/2026-10-01-method_drill.ipynb

- - -

2026-10-01 · P2 · Python-stdlib/sorting · Counter+sort drill (Ex.8): task asked for "sorted by count descending, ties alphabetical" → code used `sorted(counted.items(), key=lambda item: item[1])` with no `reverse=True` and no tiebreak key — wrong order, no tiebreak, left unsolved with no second attempt. Source: python/method_drills/2026-10-01-method_drill.ipynb

- - -

2026-10-01 · P3 · Python-slicing · Stretch drill (Ex.6): first attempt sliced `nums[4:]` instead of `nums[5:]` for "last 5", and called `.extend()` without reversing first, then printed the `.extend()` call itself (returns `None`) instead of the result → fixed in a second cell (`nums[-1:-6:-1]` + correct `.extend()` + separate print), but the fix wasn't logged as a new documented attempt per the drill's own rule. Source: python/method_drills/2026-10-01-method_drill.ipynb

---

### 📅 2026-10-02

2026-10-02 · P2 · Python-stdlib/string-methods · Method-drill Ex.8(a): asked to split a path into "the first 2 pieces" using `maxsplit`, code used `path.split('/', maxsplit=2)` → produced 3 pieces (`['usr', 'local', 'share/configs/app.yaml']`), not 2. `maxsplit` counts the number of splits performed, not the number of resulting pieces (N splits → N+1 pieces) — classic off-by-one. Correctly used `maxsplit=1` on the very next line for part (b)'s `rsplit()`, so the concept wasn't totally missing, just applied inconsistently → fix: `path.split('/', maxsplit=1)` gives the actual 2 pieces (`['usr', 'local/share/configs/app.yaml']`). Source: python/method_drills/2026-10-02-method_drill.ipynb

- - -

2026-10-02 · P2 · Python-slicing · Method-drill Ex.2: this exercise exists specifically to re-drill 10/1's mistake (comparing a reversed slice to a forward slice as if they should match). Final check printed `nums[:-5:-1] == nums[6:]` directly → `False`, which only confirms the two slices don't match *as literally written*; the exercise's actual ask ("do they match once you account for the order difference?") needed one side reversed first, e.g. `nums[:-5:-1][::-1] == nums[6:]` → `True`. The reconciliation step from the hint was skipped, so the root gap from 10/1 (treating two differently-ordered slices as directly comparable) isn't fully closed — same issue, new wrapper. Source: python/method_drills/2026-10-02-method_drill.ipynb

- - -

2026-10-02 · P3 · Python-idioms · Method-drill Ex.6: grouping-into-lists exercise explicitly asked to build the list "on first use via `.get()`" — the idiom behind Group Anagrams / Top K-style problems (`groups[category] = groups.get(category, []); groups[category].append(word)`, or `.setdefault()`). Code instead used `.get()` only as an existence check inside `if groups.get(category, None) == None: ... else: ...`. Output was correct (`{'animal': ['cat', 'dog', 'eagle'], 'plant': ['rose', 'oak']}`) but the actual `.get()`-as-default-builder one-liner wasn't practiced, and `== None` was used instead of the idiomatic `is None`. Not a wrong answer — the targeted pattern for upcoming hashing-style DSA problems just didn't land yet. Source: python/method_drills/2026-10-02-method_drill.ipynb

- - -

2026-10-02 · P2 · DSA-complexity-analysis · Best Time to Buy/Sell Stock retry: code is a single pass tracking a running min price and max profit (`mi = min(mi, p); ma = max(ma, p - mi)` in one loop, no extra per-element storage) — that's O(n) time, O(1) space. Section 3 recorded it as O(n²) time / O(n) space, which doesn't match the algorithm actually written (and doesn't match the approach described in Section 2 either, which is a single iteration). Fix: when the code is one non-nested loop with no growing data structure, the complexity is O(n)/O(1) — go re-trace it line by line against what was written, not what the brute-force version "usually" is. Source: dsa/2026-10-02-Best Time to Buy-Sell Stock-r1.md

- - -

2026-10-02 · P2 · DSA-complexity-analysis · Majority Element first attempt: complexity recorded as O(n) time, but the code builds a count dict (O(n)) then calls `sorted(d.items(), key=..., reverse=True)` (O(k log k), k = distinct values, up to n) just to read off the single largest entry — real complexity is O(n log n) time, not O(n). This is the SECOND complexity miss today of the same shape (see the Best Time to Buy/Sell Stock entry above) — specifically, `sorted()`/`.sort()` calls aren't being counted into the stated Big-O. Fix either the analysis (say O(n log n) honestly) or the code (swap the sort for a single max-tracking pass, or `max(d, key=d.get)`, to actually hit O(n)). Source: dsa/2026-10-02-Majority Element-a1.md

---

### 📅 2026-10-03

2026-10-03 · P2 · Python-dict/sorting · Method-drill Ex.8: asked to sort a dict by value descending and print ONLY the top-2 KEYS (explicit example given: `["bob", "ann"]`, explicitly NOT `[("bob", 95), ("ann", 90)]`) — first attempt printed `sorted(scores.items(), key=..., reverse=True)[:2]` directly, i.e. the raw (key, value) tuples, the exact wrong shape the prompt had already ruled out. Attempt 2 tried `dict(aa).keys()` to recover, but that returns ALL 4 keys (no slicing applied after the dict conversion), still not top-2-only. Attempt 3 finally got it right: slice first (`aa[:2]`), then unpack just the key from each tuple (`[x for x, _ in aa[:2]]`) → `['bob', 'ann']`. Real gap: the sorting logic was correct from the first try every time — this was purely a result-shape/requirement-reading miss, same family as the 9/26 Top-K-Frequent "k" misread. Fix: when a prompt gives an explicit "not X, but Y" output example, check the printed value against that example before moving on, not just the sort order. Source: python/method_drills/2026-10-03-method_drill.ipynb

---

### 📅 2026-10-04

2026-10-04 · P2 · Python-dict/sorting · Method-drill Ex.10: prompt explicitly warned "print a list of just the name values... not the whole sorted list of dicts" (named as the same shape-discipline trap as Ex.1) — code computed `sorted_employees = sorted(employees, key=lambda emp: emp["salary"], reverse=True)` and printed that directly, never extracting `"name"` or slicing it down, the exact mistake the prompt pre-warned against. Third occurrence of this same shape-misread pattern (9/26 Top-K-Frequent "k" meaning, 10/3 Ex.8 top-2-keys-not-tuples) — not yet fixed. Fix: `[emp["name"] for emp in sorted_employees]`, and needs a clean redo in a future drill since the pattern is repeating, not a one-off. Source: python/method_drills/2026-10-04-method_drill.ipynb

---

### 📅 2026-10-06

2026-10-06 · P2 · DSA-two-pointers/complexity · Two Sum II first attempt: reused the plain Two Sum hash-map solution (`d[num] = index`, look up `target - num`) on a SORTED array. Output is correct, but it uses O(n) extra space and ignores the problem's O(1)-space constraint, which is the whole point of the sorted input (two pointers). Section 3 also recorded Time as O(n^2) when the single loop with O(1) dict lookups is O(n). Edge cases were written as "none". Two misses in one file: wrong tool for the constraint, and complexity stated without tracing the code. Fix: when the input is sorted, reach for two pointers (`L`, `R`, move `L` up if sum is too small, `R` down if too big) and state O(n) time / O(1) space; before writing Big-O, count passes over the input. Same under-stated-complexity family as 10/2 (twice) and 10/7. Source: dsa/Week-02_Oct-05_to_Oct-11/2026-10-06-two sum II-a1.md

---

### 📅 2026-10-07

2026-10-07 · P3 · DSA-two-pointers · Container With Most Water r1: first code moved both pointers every iteration (`L += 1; R -= 1`), skipping candidate pairs; self-caught and fixed to move only the shorter wall (`if height[L] < height[R]: L += 1 else: R -= 1`). Also stated Time as O(n^2) for what is a single-pass O(n) two-pointer solution, the same complexity-misstatement family as 10/2 and 10/6. Fix: before writing complexity, count passes over the input; a pointer pair that each move at most n steps is O(n). Source: dsa/Week-02_Oct-05_to_Oct-11/2026-10-07-Container With Most Water-r1.md

---

### 📅 2026-10-08

2026-10-08 · P3 · Python-string-methods · Method-drill Ex.9(b): prompt asked for keys joined by `", "` (comma + space), code used `",".join(sorted(kwargs))` → returned `level,name,team` instead of `level, name, team`. Sorting and `**kwargs` logic were right; just a delimiter misread. Fix: `", ".join(sorted(kwargs))`. Source: python/method_drills/2026-10-08-method_drill.ipynb

- - -

2026-10-08 · P2 · Python-dict/counting · Method-drill Ex.7: prompt (and the code comment) said characters appearing MORE than once, as a sorted list; first attempt used `d[c] > 2` and no `sorted()` → printed `['e']` instead of `['e', 'k', 'o']`, no crash, wrong answer went unnoticed until the morning review. Same misread-the-exact-ask habit as 10/8 Ex.9b (delimiter) and the result-shape misses on 10/3 and 10/4. Fix (Attempt 2 cell): `sorted([c for c in d if d[c] > 1])`. Habit fix: write the prompt phrase as a comparison in a comment ("more than once" = count > 1) before coding. Source: python/method_drills/2026-10-08-method_drill.ipynb

---

### 📅 2026-10-09

2026-10-09 · P3 · DSA-strings · Encode and Decode Strings r1 (length-prefix scheme): encode was right, decode had two bugs. (1) `length = int(s[index-1])` reads exactly one digit before `#`, so any word of length 10 or more decodes wrong (`"12#..."` gives 2, not 12). (2) A `for index, char in enumerate(s)` loop was nested inside `while i < len(s)`, so every pass rescanned the whole string from 0 and `i` was never used to resume where the last word ended; the first version also used `i <= len(s)` and `s[index-i]`. Needed help to land the fix. Fix: no `for`, walk with `i`: find the next `#` from `i` with a `j` pointer, `length = int(s[i:j])`, take `s[j+1 : j+1+length]`, then `i = j + 1 + length`. Edge cases listed ("numbers in string, separator") were never tested against the code. Source: dsa/Week-02_Oct-05_to_Oct-11/2026-10-09-encode decode string-r1.md

---

### 📅 2026-10-10

2026-10-10 · P2 · DSA-sets · Longest Consecutive Sequence a1: three bugs in one file. (1) `seen = set()` was never filled from `nums`, and the loop ran `for x in seen`, so it iterated an empty set and the function always returned 0. (2) The run-start check was inverted: `if x-1 in seen` instead of `if x-1 not in seen`, so it would have counted from the middle of runs, not the start. (3) `run` and `step` were mixed: `run` was incremented but never used, and `best = max(step, best)` compared the wrong variable. Approach, complexity and edge-case sections were left as the unfilled template, so none of this was caught before coding. Fix: `seen = set(nums)`, loop over `seen`, start a run only when `x-1 not in seen`, use one counter for the run length. See lessons/06-hash-set-sequence-starts.md. Source: dsa/Week-02_Oct-05_to_Oct-11/2026-10-10 longest consecutive sequence-a1.md

- - -

2026-10-10 · P2 · Python-fundamentals · Method-drill Ex.4 (chain walk): asked to keep moving "as long as the CURRENT key exists" in `next_step`; code used `while next_step[start] in next_step`, which checks the NEXT position, not the current one. On `a→b→c→d` it counted 2 steps instead of 3 (stopped one hop early), and it would raise `KeyError` if `start` were ever not a key. The printed final position (`d`) looked right only because it was read as `next_step[start]`. Off-by-one from checking the wrong end of the hop, uncaught during the drill. Fix: `while start in next_step: start = next_step[start]; count += 1`. Same chain-walk idea as the Longest Consecutive Sequence inner loop. Source: python/method_drills/2026-10-10-method_drill.ipynb

---

### 📅 2026-10-12

2026-10-12 · P2 · Python-fundamentals · Method-drill Ex.1 (chain walk, repeat of 10/10 Ex.4): wrote `while hop[start] in hop`, which checks the NEXT position, not the current one. On `a→b→c→d` it counted 2 steps instead of 3, and it would raise `KeyError` if `start` were not a key. The "on paper" count was also 2 (there are 3 arrows: a→b, b→c, c→d), so the miss started before the code. The printed final position (`d`) looked right only because it was read as `hop[start]`. Second time in 3 days for the same off-by-one. Fix: `while start in hop: start = hop[start]; count += 1`, then print `start`. Habit fix: test the loop on the first and the last node by hand before running. Source: python/method_drills/2026-10-12-method_drill.ipynb

- - -

2026-10-12 · P3 · Python-builtins · Method-drill Ex.3(a): asked whether EVERY cell is exactly one character; wrote `all(char for char in board_row if len(char)==1)==len(board_row)`, which filters inside the generator and compares a bool to a length, printing `False` when the answer is `True`. Fix: `all(len(cell) == 1 for cell in board_row)`. The condition goes in the expression, not in a trailing `if`. Source: python/method_drills/2026-10-12-method_drill.ipynb

- - -

2026-10-12 · P2 · Python-stdlib · Method-drill Ex.4: `defaultdict` took three attempts. Attempt 1 `defaultdict(col, set())` (TypeError: first argument must be callable), attempt 2 `defaultdict(set).append(dig)` (AttributeError: a set has `.add`, not `.append`, and the dict was re-created inside the loop), attempt 3 correct for (a). Then (b) `Counter(by_col)` counted the sets themselves, not the number of pairs per column; (c) and (d) not done before the stop. Fix: `by_col = defaultdict(set)` once, outside the loop, then `by_col[col].add(dig)`; for (b) `counts[col] += 1` with `defaultdict(int)`, or `Counter(col for col, _ in pairs)`. Source: python/method_drills/2026-10-12-method_drill.ipynb

- - -

2026-10-12 · P2 · DSA-hashing · Valid Sudoku a1: wrote `if digit in (rows[r], cols[c], boxes[box]): return False`. That asks "is the digit one of these three set objects?", so it compares a string to a tuple of sets and is never true. The function returned True for every board, including invalid ones, and no error was raised. Rows, columns and box index (`(r // 3) * 3 + c // 3`) were all right; the check itself was the bug. Fix: `if digit in rows[r] or digit in cols[c] or digit in boxes[box]: return False`, one `in` per set. Habit fix: before running, say out loud what `x in (a, b)` tests (equality against a and b, not membership inside them), and run one board that must return False. Got there by reading the lesson 05 walkthrough, so the file is "solved with help". Source: dsa/Week-03_Oct-12_to_Oct-18/2026-10-12-Valid sudoku-a1.md

---

### 📅 2026-10-13

2026-10-13 · P2 · DSA-hashing · Longest Consecutive Sequence a1: wrote the run-start check as `if x-1 in seen:` (backwards). That counts runs only from numbers that are NOT run starts, so every real start is skipped. The code returned `best - 1` for the test input and would return 0 when the list is one clean run. Fix: `if x-1 not in seen:`, so only the first number of a run starts the count. Habit fix: before running, say out loud what the `if` is selecting ("only numbers whose predecessor is missing"), then run `[100,4,200,1,3,2]` (expect 4). It was caught by running the sample, not by reading the code. The lesson 06 note already said `x - 1 not in seen`, so this was a transcription slip, not a missing concept. Source: dsa/Week-03_Oct-12_to_Oct-18/2026-10-13-longest consecutive sequence-a1.md

---

### 📅 2026-10-14

2026-10-14 · P1 · AWS-bedrock · `scripts/bedrock_hello.py` (`converse` on `amazon.nova-micro-v1:0`, eu-north-1) failed with `ValidationException: Operation not allowed`. Not a code or IAM bug: the IAM user has AdministratorAccess, and the same error came back for the `eu.` inference profile, Nova Lite, Nova 2 Lite, Claude Haiku 4.5 and us-east-1, so the block is account-wide. One probe in eu-west-1 returned `AccessDeniedException: Your account is currently being verified (normally < 2 hours)`, so the likely cause is a new AWS account still in verification / Bedrock not yet enabled for it. Side finding: in eu-north-1 the base ID `amazon.nova-micro-v1:0` only supports INFERENCE_PROFILE, so once the account is cleared use `eu.amazon.nova-micro-v1:0`. Second bug waiting behind it: `response["output"]["message"][0]["content"]` should be `response["output"]["message"]["content"][0]["text"]` (`message` is a dict, not a list). Fix: wait for verification and re-run, and if it persists after a few hours check Billing for a valid payment method and open an AWS Support case; then switch the model ID to the `eu.` profile and fix the response indexing. Habit fix: when an API error looks like a code bug, test a second model and region before changing code. Source: scripts/bedrock_hello.py

### 📅 2026-10-16

2026-10-16 · P3 · testing/deps · pytest warned that httpx is deprecated (TestClient dependency) -> installed httpx2, warning gone, CI #6 green

- - -

2026-10-16 · P1 · AWS-bedrock · Follow-up to the 14 Oct entry: the new Free-plan account stayed blocked for 3 days (14 to 16 Oct). `converse` returned `ValidationException: Operation not allowed` on every model and region, and AWS Support denied both cases ("can't approve your request... depends on regional factors, payment history, and account usage" and "account does not currently meet the eligibility requirements"). So this was an account-level eligibility block, not a code, IAM or quota problem. Fix: I switched the capstone credentials to my own main AWS account (IAM user, foundation models already available, no free credits). Checked in order: `sts.get_caller_identity` (right account), `bedrock.list_foundation_models` (123 models), `converse` on `amazon.nova-lite-v1:0` (worked), then `scripts/bedrock_hello.py` on `eu.amazon.nova-micro-v1:0` in eu-north-1 (worked). The first call on the main account returned `AccessDeniedException: Your account is currently being verified` once, then worked on retry; the cause is NOT established (an AI summary guessed backend propagation delay, which I could not verify). Before -> after: 0 successful Bedrock calls in 3 days -> working call, real cost from now on (cash cap $60, budget alerts to be set). Side finding: region mismatch, `Session().region_name` was `eu-north-1` while some tests ran in `us-east-1`; always pass `region_name` explicitly. Habit fix: when a vendor blocks the account, run the same code against a second account early instead of waiting on a support queue. Source: scripts/bedrock_hello.py


- - -

2026-10-16 · P2 · Python-logging · Task 3 request logging: first version set `status` with `"response" in locals()` checks in `finally`, which never matched, so every request would have logged `status=503`. After fixing that, I added `result, usage = triage_ticket(...)` inside the `try` and read `usage.get(...)` in `finally`, but `usage` was only assigned on success. On the 502 and 503 paths `triage_ticket` raised first, so `finally` raised `UnboundLocalError` and 6 tests failed (3 bad-model-output 502 cases, the 503 test, `test_logs_on_502`, `test_logs_on_503`). Before -> after: 6 failed / 8 passed -> 14 passed. Fix: set `status = "500"` and `usage: dict = {}` before the `try`, assign `status` in each branch, and read tokens with `.get(..., 0)`. Habit fix: a variable read in `finally` must be assigned before the `try`, because `finally` runs on every path, including the ones that fail early; the failure paths are the ones to test first. Source: api/main.py

---

### 📅 2026-10-18

2026-10-18 · P2 · testing/imports · Gate redo (blank file, `C:\gate_r1`): could not recall the TestClient import, so the clock stopped on a lookup before the first API test existed. Fix: `from fastapi.testclient import TestClient` (it lives under `fastapi.testclient`, not `fastapi`). Habit fix: write the three FastAPI test imports from memory once a day until they are automatic (`FastAPI`, `HTTPException`, `TestClient` is in the 18 Oct method drill). Source: tests/test_main.py

- - -

2026-10-18 · P2 · testing/pytest · Gate redo: the fixture that returns the TestClient was named `test_client`, but the tests asked for a parameter called `client`, so pytest could not match them. Fix: the fixture name must equal the argument name, so `@fixture def client(): return TestClient(app)` and `def test_valid(client, ...)`. Habit fix: write the test function signature first, then name the fixture to match it. Source: tests/test_main.py

- - -

2026-10-18 · P2 · testing/api · Gate redo: wrote `app.post("/incidents", json=...)` in the valid-body test instead of `client.post(...)`. `app` is the FastAPI object, where `.post` is the decorator that REGISTERS a route; `client` is the TestClient that SENDS a request. Fix: `res = client.post("/incidents", json=valid_ticket)`. Habit fix: in a test, the thing being called is always the client, never `app`. Source: tests/test_main.py

- - -

2026-10-18 · P2 · testing/pytest · Gate redo: forgot how to assert that bad data raises a validation error in the model test; could not recall `pytest.raises`. Fix: `with pytest.raises(ValidationError): Incident.model_validate(bad_data)` (the call that should fail goes INSIDE the `with`, and the test passes BECAUSE the error is raised). Habit fix: 18 Oct method drill Ex.5 and Ex.6 drill the import and the pattern. Source: tests/test_model.py

- - -

2026-10-18 · P3 · lint/ruff · Found by the coach reading `C:\gate_r1`: `res = Incident.model_validate(invalid)` inside the `pytest.raises` block assigns a variable that is never used, so `ruff check .` reports F841 and the capstone CI ruff step would go red on the same pattern. Fix: drop the assignment and call `Incident.model_validate(invalid)` on its own. Habit fix: run `ruff check .` before saying a drill is done. Source: tests/test_model.py

---

### 📅 2026-10-19

2026-10-19 · P2 · api/dependency-injection · `api/main.py` read-aloud (missed question 1 from 17 Oct): could not say why `create_ticket` takes `client=Depends(get_bedrock_client)` instead of creating the boto3 client inside the function or at module level. Reason: `Depends` makes FastAPI call `get_bedrock_client()` for each request and pass the result in as `client`. The route never builds its own client, so (1) tests can swap it with `app.dependency_overrides[get_bedrock_client] = lambda: fake_client` and run with zero AWS calls, which is how the 502 and 503 tests work; (2) the region and the timeout/retry `config` live in one place; (3) nothing talks to AWS or needs credentials at import time. Fix: say it as "the dependency is the seam where tests replace Bedrock". Side note: as written, a new boto3 client is built on every request; fine for now, cache it if latency matters later. Habit fix: before saying a line of `main.py` is understood, name what breaks if it is removed (here: tests would need real AWS). Source: api/main.py

- - -

2026-10-19 · P2 · api/timeouts · `api/main.py` read-aloud (missed question 2 from 17 Oct): did not understand `Config(connect_timeout=15, read_timeout=30, retries={"max_attempts": 3, "mode": "standard"})`. Now understood. `connect_timeout` is the longest wait (seconds) to open the network connection to the Bedrock endpoint; if it is hit, the call fails before any model work starts, so it points at network or endpoint trouble. `read_timeout` is the longest wait for the response bytes after the request was sent; with `converse` (not streaming) the model's whole generation time counts as waiting, so a slow or long answer over 30 s fails even though Bedrock is still working. Retries in `standard` mode re-send on timeouts, so per botocore docs one request can take several times 30 s before it finally fails (worst case roughly 2 min with 1 try + 3 retries), which is longer than most API gateways and clients will wait. Fix: pick the timeouts from the real latency numbers (Wk12), and keep the worst case (timeout x attempts) under the caller's own limit. Habit fix: when a config value has a number, write the unit and the worst case next to it in the code comment. Source: api/main.py

---

### 📅 2026-10-21

2026-10-21 · P2 · api · botocore timeouts returned 500 instead of 503: `ReadTimeoutError` and `ConnectTimeoutError` derive from `BotoCoreError`, not `ClientError`, so `except ClientError` in `create_ticket` missed them and the exception escaped as an unhandled 500 ("your code is broken" instead of "try again later"). Proved first with `test_timeout_returns_503` (fake client raising `ReadTimeoutError(endpoint_url="https://bedrock")`): it failed with the raw `ReadTimeoutError`. Before -> after: 1 failed -> passing. Fix: `except (ClientError, BotoCoreError)` in api/main.py, so both timeout classes (and other botocore client-side errors) map to 503. Habit fix: before relying on an `except`, check the exception's base classes (`ReadTimeoutError.__mro__`) and write the failing test first. Source: api/main.py, tests/test_api.py

---

### 📅 2026-10-23

2026-10-23 · P2 · DSA-sliding-window · you removed s[right] from the set instead of s[left] → corrected to window_state.remove(s[left])

---

### 📅 2026-10-24

2026-10-24 · P1 · api/dependency-injection · Task 2 (structured output): rewrote `triage_ticket` to call `runnable.invoke(prompt)` but left `get_bedrock_client()` in `api/main.py` as the dependency, so the route would have passed a raw boto3 client into `.invoke()`. A boto3 client has no `.invoke`, so every request would raise `AttributeError`, which no `except` catches, so every ticket would return 500. Found on review before the first real call, not by a test. Fix: `def get_runnable(): return build_triage_runnable()` and `Depends(get_runnable)`. The model is still built lazily, so nothing calls AWS at import time. Habit fix: when a function's parameter changes type (client to runnable), grep for every caller and every `Depends` that feeds it before running. Source: api/main.py

- - -

2026-10-24 · P2 · api/timeouts · Task 2: the botocore `Config(connect_timeout=15, read_timeout=30, retries=...)` stayed in `api/main.py` and only fed the old boto3 client. `ChatBedrockConverse(...)` was built without it, so the LangChain call silently ran on default timeouts and retries, and the 503 timeout mapping from 10/21 would have been guarding settings that no longer applied. Nothing crashed, so no test noticed. Fix: move `config` into `api/triage.py` and pass `config=config` to `ChatBedrockConverse`; delete the dead `get_bedrock_client`, `boto3` and `Config` from main.py. Habit fix: after swapping a client, list every setting the old one carried (region, timeouts, retries) and check each one reached the new one. Source: api/triage.py, api/main.py

- - -

2026-10-24 · P2 · testing/dependency-overrides · Task 3: tests were half-migrated. `make_client` first still overrode `get_bedrock_client`, which nothing depends on anymore, so the override did nothing and every test would have called the real `get_runnable()` and hit AWS. Then `FakeRunnable` had no `invoke`, tests still passed `text=` to it, the old `FakeClient.converse` fakes no longer matched, and `TimeoutClient` / `FailingRunnable` were deleted but still used (ruff F821 on both). Before -> after: 13 ruff errors and a suite that would call AWS -> ruff clean and 19 passed, zero AWS calls. Fix: one `FakeRunnable(result=None, error=None)` with `.invoke(prompt)`, override `get_runnable`, and rewrite the old tests (bad-JSON cases deleted, since the output is no longer parsed by my code; token log assertions changed to 0). Habit fix: after changing a dependency, check that the test override key is the same function the route uses, and run the suite with no AWS credentials to prove nothing escapes. Source: tests/test_api.py

- - -

2026-10-24 · P3 · lint/ruff · Task 4: `uv run ruff check .` reported 13 errors: the old `_triage_ticket` and `import json` left in `api/triage.py`, an unused `MODEL` constant, an inner import inside `get_runnable()`, unsorted imports, about 10 unused imports in tests/test_api.py, and two E712/E501 hits in the untracked `scratch/` scripts. Fix: delete the dead code, `ruff check . --fix`, and add `exclude = ["scratch"]` to `[tool.ruff]`. Also removed the leftover "Reply should contain only the keys..." prompt line, since `with_structured_output` already carries the schema. Habit fix: run `ruff check .` after every refactor, not only at the end. Source: api/triage.py, tests/test_api.py

- - -

2026-10-24 · P3 · shell/windows · Task 4.1: pasted `curl -X POST ... -d @ticket.json` into PowerShell. There `curl` is an alias for `Invoke-WebRequest`, which has no `-X` / `-H` in curl's meaning, and `@ticket.json` is parsed as splatting (`SplattingNotPermitted`, then `Cannot bind parameter 'Headers'`). The request never reached the API. Fix: `curl.exe` (the real binary) with the path quoted: `curl.exe -X POST localhost:8000/tickets -H "Content-Type: application/json" -d "@ticket.json"`. Habit fix: on Windows PowerShell always type `curl.exe`. Source: ticket.json

- - -

2026-10-24 · P3 · tooling/files · Task 4.1: after switching to `curl.exe`, it failed with `Failed to open ticket.json` because the task said to use a JSON file but I never created one. Fix: create `ticket.json` (a body matching the `Ticket` model) in the folder curl runs from; the real call then returned 200 `{"category":"network","severity":"medium","confidence":0.85}`. Habit fix: when a step says "use file X", `ls` for it first. Source: ticket.json

- - -

2026-10-24 · P2 · ci/dependencies · Pushed Task 2-4 and CI went red: `pytest` failed at collection with `ModuleNotFoundError: No module named 'langchain_aws'` (traceback: tests/test_api.py → api/main.py → api/triage.py:4). The workflow installs its own hand-typed list (`pip install "fastapi[standard]" boto3 httpx2 pydantic pytest ruff`) instead of reading `pyproject.toml`, so the new `langchain-aws` dependency was never installed there. It passed locally because `uv run` installs from `pyproject.toml` / `uv.lock`; `ruff check .` passed in CI because ruff does not import code. Before -> after: 1 collection error (6 of 19 tests collected, `test_api.py` never loaded) -> fix pushed. Fix: add `"langchain-aws>=1.9.0"` to the `pip install` line in `.github/workflows/ci.yml`; switching CI to `uv sync` + `uv run pytest` so it uses the lockfile is a separate decision. Habit fix: when a commit adds an import of a new package, add it to the CI install step in the same commit, and check the workflow's install line against `pyproject.toml`. Source: .github/workflows/ci.yml

- - -

2026-10-26 · P2 · DSA-two-pointers · 3Sum `-r4` cold retry: first draft had `if nums[i] == nums[i-1]: continue` with no `i > 0` guard (at i=0 it compares to `nums[-1]`, the last element), never moved `l` and `r` after a match (infinite loop), and had no skip-equal-values loops for the two pointers after a match (the duplicate rule was only on the outer loop). A misplaced `if ... continue` inside the `while` skipped nothing. Needed the notes after 30 min; second cold failure on this problem in 2 days (also the 25 Oct audit). Fix: `if i > 0 and nums[i] == nums[i-1]: continue`; after a match `l += 1; r -= 1`, then `while l < r and nums[l] == nums[l-1]: l += 1` and `while l < r and nums[r] == nums[r+1]: r -= 1`. Habit fix: write the duplicate rule in words in Section 2 ("skip a value equal to the one before it, at the fixed index and at both pointers") and hand-test `[0,0,0,0]` and `[-1,-1,0,1]` before submitting. Source: dsa/Week-05_Oct-26_to_Nov-01/2026-10-26-3 sum-r4.md

- - -

2026-10-26 · P3 · api/error-handling · Code Q&A Q9: wrote that the API retries once on a 502 and left the restate empty. Reality: the API never retries. 502 = Bedrock answered but the output failed schema validation (`ValueError`/`ValidationError`); a retry of a temperature-0 model rarely changes a wrong format. 503 = Bedrock unreachable, throttled or timed out; botocore retries those inside the client (`max_attempts=3` means 4 calls, worst case 4 x (15+30) = 180 s) before the API returns 503. They are separate exceptions, so whichever Python raises first is the one handled. Fix: restated correctly in `2026-10-25-code-answers.md`. Habit fix: when asked what a status code does, point at the line in `main.py` that returns it instead of recalling. Source: daily-todos/2026-10-25-code-answers.md Q9

- - -

2026-10-27 · P2 · scripts/tooling · `scripts/run_baseline.py` broke after the 24 Oct refactor changed `triage_ticket`'s signature. Nothing runs the script automatically (no test, not in CI), so it failed only when run by hand, and it has no `__main__` guard, so importing it fires 20 Bedrock calls. Fix: pass `runnable=` to `triage_ticket`, move the logic into `main()` and call it under `if __name__ == "__main__":`, add a per-ticket print (id, expected, got) so the number can be explained. Habit fix: when a function signature changes, grep for every caller (`scripts/` too), and keep scripts import-safe. Source: scripts/run_baseline.py

- - -

2026-10-27 · P2 · DSA-two-pointers · 3Sum `-r2` first draft skipped duplicates in the wrong direction: `while nums[l] == nums[l+1]` right after `l += 1`, with no `l < r` bound, so the judge raised index-out-of-range. Found from the error, not by hand-testing. Fix: after moving both pointers, compare with the previous element: `while l < r and nums[l] == nums[l-1]: l += 1`. Habit fix: write the duplicate rule in words in Section 2 and hand-test `[0,0,0,0]` and `[-1,-1,0,1]` before submitting. Source: dsa/Week-05_Oct-26_to_Nov-01/2026-10-27-3sum-r2.md

- - -

2026-10-28 · P2 · DSA-sliding-window · Longest Substring Without Repeating Characters `-r1` first draft (kept in the file's Section 5): `if s[right] not in ws: ws.add(s[right])` ran BEFORE `while s[right] in ws:`, so the while condition was always true right after the add and the window was emptied on every step ("abc" would return 0). Fixed in the final code by checking the duplicate first and adding after: `while s[right] in ws: ws.remove(s[left]); left += 1` then `ws.add(s[right])`. Habit fix: write the order in words in Section 2 ("shrink until s[right] is no longer in the window, THEN add it") and hand-test `"abc"` and `"abba"` before submitting. Source: dsa/Week-05_Oct-26_to_Nov-01/2026-10-28-LSWRC-r1.md

- - -

2026-10-28 · P2 · DSA-sliding-window · Permutation in String `-a1` first draft (Section 5): window set up as `right = len(s1)` (exclusive end) with the loop `while right < len(s2) - 1`, so the last window was never compared (e.g. s1="ab", s2="ba" returns False). Final code fixed to `right = window - 1` (inclusive end), `while right < len(s2)` and `s2[left:right+1]`. Related: Section 3 says O(n log n), but the code rebuilds a `Counter` for every window, which is O(n*m) time (n = len(s2), m = len(s1)); O(1) space since the alphabet is 26. Habit fix: decide inclusive vs exclusive end in words before the loop, hand-test the last window, and derive complexity from the work done per window. Source: dsa/Week-05_Oct-26_to_Nov-01/2026-10-28-Permutation in String-a1.md

- - -

2026-10-28 · P3 · DSA-hashing · Group Anagrams `-r1` first draft (Section 5): used `r[sorted(word)]` as the dict key, but `sorted()` returns a list and lists are unhashable (TypeError). Fixed in the final code with `"".join(sorted(word))`. Section 3 also says O(n log n) time and O(1) space; real is O(n * k log k) time (k = longest word) and O(n * k) space for the groups. Habit fix: before using something as a dict key, ask "is it hashable?" (str, int, tuple yes; list, dict, set no), and count the sort cost per word in the complexity. Source: dsa/Week-05_Oct-26_to_Nov-01/2026-10-28-group anagrams-r1.md

- - -

2026-10-28 · P3 · Python-collections · Method drill 28 Oct Ex.2: wrote `Counter(rows)` on a list of dicts to count the `type` field; dicts are unhashable, so this raises TypeError, and the notebook has no Attempt 2 fix cell (the bottom says 1 fix). Fix: feed Counter only the field: `dict(Counter(r["type"] for r in rows))`. Same root as the Group Anagrams list key the same day: whatever you count or use as a key must be hashable. Habit fix: before Counter/dict/set, ask "what exactly is each item I am feeding in?", and always write the Attempt 2 cell. Source: interview-runway/python/method_drills/2026-10-28-method_drill.ipynb

- - -

2026-10-29 · P3 · DSA-sliding-window · LRCR `-a1` (28 Oct): restated the problem correctly (longest substring of one letter after at most k replacements) but Section 2 planned to "find the longest substring without repeating chars first, then replace around it", which is a different problem; 25 min, no code, an LLM explanation did not land. On 29 Oct `-a2` the window condition `(right - left + 1) - max_freq > k` was written correctly, but the one-line approach still says `< k` while the code says `> k`. Habit fix: before any code, write the one condition that makes the window INVALID in words (here: window size minus count of the most common letter is more than k), and make the approach text match the code. Source: dsa/Week-05_Oct-26_to_Nov-01/2026-10-28-LRCR-a1.md, 2026-10-29-LRCR-a2.md


- - -

2026-10-30 · P2 · DSA-sliding-window · LRCR `-r1` (30 Oct, the cold retry owed since 28 Oct): the file is the Longest Substring Without Repeating Characters solution under the LRCR title (restate says "longest substring without repeating characters", code is `lengthOfLongestSubstring`, file is the same size and 1 minute newer than `2026-10-28-LSWRC-r1.md`). That is a different problem, so LRCR is still not solved. Second time the same misread as 28 Oct (LRCR `-a1`: non-repeating substring instead of replacement). Habit fix: open the LeetCode page for the problem named in the file, copy the signature (`characterReplacement(self, s, k)`) into the file first, and write the window-INVALID condition in words before any code. Never reuse another problem's file as a starting point. Source: dsa/Week-05_Oct-26_to_Nov-01/2026-10-30-LRCR-r1.md


- - -

2026-10-30 · P3 · DSA-stack · Valid Parentheses `-a1` first draft (Section 5): `stack[-1]` is read before checking the stack is empty, so input like `")"` raises IndexError; the branches `elif item in chars and ...` repeat the test and the final `else` can never run. Fixed only after switching to the lesson skeleton (empty check, then pop, then compare), yet Section 6 says "solved clean" with no mention of the skeleton. Habit fix: for every pop/peek, ask "what if the stack is empty?" first, and tick "Yes, needed notes" when the lesson skeleton was used. Source: dsa/Week-05_Oct-26_to_Nov-01/2026-10-29-valid-parentheses-a1.md


- - -

2026-10-31 · P3 · retrieval · Confusable question G-28 "the team inbox bounces mail but my own mail comes in fine" (expected RB-007 shared mailbox full) ranked 4th at chunk size 1000/100 (top 3: RB-015 bounce 550 5.7.1, RB-029 mail not received, RB-005 mailbox full); at 250/40 and 500/50 it ranked in the top 3. At 1000 every runbook is one chunk (30 chunks), so the vector averages the whole runbook; the question says "team inbox" and "bounces" while RB-007 says "shared mailbox", and the other email runbooks match "bounce" and "mail" more strongly. Likely cause (not yet tested): topic dilution in big chunks of near-identical email runbooks. Fix: use 500/50 (chosen) and add more confusable questions so n=5 is not decisive. Habit fix: check how many chunks a config produces and read the top-3 chunk text for a miss before blaming the embedding model. Source: rag/RESULTS.md, `python -m rag.evaluate 1000 100`


- - -

2026-10-31 · P2 · deploy · Docker Desktop shows "You have been signed out ... Membership in the [unisysdock] organization is required. Sign in enforced by your administrators (via Registry key)" on the company laptop: container tooling is blocked by IT policy, so the playbook's hello-world image build and ECR push cannot run locally. Not a code bug; an environment limit found at the Docker pre-flight. Fix: do not work around the policy (no registry edits, no other container engines on the managed laptop); ask the internal IT chatbot what is approved; plan the deploy so no local Docker is needed (zip-packaged Lambda, or build the image in GitHub Actions with OIDC, already planned for Wk11). Habit fix: check tool restrictions on the machine in week 1, not at the deploy step. Source: Docker Desktop sign-in screen, 31 Oct


- - -

2026-11-01 · P3 · retrieval · Confusable G-28 "the team inbox bounces mail but my own mail comes in fine" (expected RB-007 shared mailbox full) is never ranked first: RB-015 is #1 at 250/40 and 500/50 with the same distance 0.5610 at both sizes (RB-007 rank 3 at 250, rank 2 at 500). TESTED with scores and chunk text: the winning chunk is RB-015's title-only chunk ("# RB-015: email bounced with 550 5.7.1 message rejected (email) | Categories: email"), which is identical at both sizes, so chunk size did not change it. The question has the word "bounces" and that title has "bounced", while RB-007 never says bounce, team or inbox. The other 4 confusables (G-26, G-27, G-29, G-30) ranked 1st at both sizes, so G-28 alone explains the confusable MRR of 0.867 (250/40) and 0.9 (500/50): (4 + 1/3) / 5 and (4 + 1/2) / 5. This also corrects the 31 Oct guess: at these sizes the cause is a short title chunk matching one word, not topic dilution (dilution at 1000/100 is still untested). Fix (not applied): a query rewrite or synonym step (team inbox = shared mailbox) or keep the title with the steps in one chunk; test it on G-28 only after adding more confusable questions, since n=5 is too small to tune on. Habit fix: for any rank 2 or 3, print distance and the winning chunk text, and check if the winner is a title or header chunk. Source: scratch/rank_detail.py (uncommitted), rag/runbooks/RB-015.txt, RB-007.txt

- - -

2026-11-01 · P3 · retrieval · Confusable G-28 (same question as above, a different cause): the RB-007 chunk that scored best is not the one with the key evidence. TESTED: at 500/50 RB-007's best chunk is the last step ("5. Verify new mail arrives in the shared mailbox and the error is gone.", distance 0.6287); at 250/40 it is steps 4 and 5 (0.6713, behind RB-029 at 0.6563 by only 0.015). The sentence that matches the question's second half, "the user's own mailbox still receives mail normally", is in step 1, and that chunk did not score best for this question. Not tested: why step 1 scored lower (it shows up for G-29 at 500/50 at 0.6768, so it exists as its own chunk) and whether a query that says "shared mailbox" would flip it. Fix (not applied): none yet; first print the step-1 chunk's distance for G-28 and try the same question reworded. Habit fix: when the expected runbook ranks low, list ALL its chunk distances, not only its best one, to see if the diagnostic line is being found. Source: scratch/rank_detail.py (uncommitted), rag/runbooks/RB-007.txt


- - -

2026-11-01 · P3 · python/testing · Blank-file drill attempt 1 (Sun afternoon: Pydantic model, POST route, tests) took 30 min with 6 lookups, so it failed the under-20-min / 0-lookup rule. Named lookups: the `BaseModel` import, the `StringConstraints` import, the `fastapi.testclient` `TestClient` import path, and the regex (`pattern=`) syntax inside `StringConstraints`; the other 2 were named on 3 Nov: how to create a `TestClient` from `app`, and how to call `client.post()`. Cause: imports and constraint syntax are recognised when read but not recalled when writing. Fix: redone the same evening on a new variant in a new folder: Part A 13 min, Part B about 7 min, 0 lookups (his word; total about 20, not under 20). Habit fix: write the import lines (`BaseModel`/`Field` or `StringConstraints`, `TestClient`, `pytest`) and one constrained field with a pattern from memory in the Mon method drill and the Wed mini drill; name every lookup of a weekly drill in the log the same night. Source: drill 1 Nov (his word), `test_main.py` screenshot of the redo


- - -

2026-11-02 · P3 · retrieval · Prepended the runbook title to every chunk at 500/50 (rag/index.py, collection renamed to runbooksv2_ so the index really rebuilt). Result: hit@3 1.0 -> 1.0, hit@5 1.0 -> 1.0, MRR 0.983 -> 0.961, confusable MRR 0.9 -> 0.767, so no gain and slightly worse. TESTED: only the before/after numbers. Not tested: which confusable questions dropped and why (guess: same title words in every chunk pull similar runbooks closer). Fix: not applied, keep plain 500/50. Habit fix: before choosing a change, check there is room to improve (hit@5 was already 1.0), and print the per-question ranks before and after so the cause is seen, not guessed. Source: before and after.txt, rag/RESULTS.md


- - -

2026-11-02 · P3 · python/slicing · Method drill 2 Nov, found by coach on 3 Nov: Ex. 6 asked for every 2nd item from index 1; he wrote `[n for n,i in enumerate(nums, start=1) if i%2==0]` (filters by value being even and returns indexes) instead of `nums[1::2]`; it printed `[2, 4, 6]` only because the list is 1..7. Same drill, Ex. 2: the found-branch was `print(1)` (a fixed number) instead of `i`; it looked right because the test item was missing from the list. Both exercises had no Attempt 2 cell and the notebook says 0 fixes and nothing looked up. Fix: `nums[1::2]` and print `i`. Habit fix: after every drill exercise, change the input once (a value that is found, a longer list) and re-run before ticking it; slice form is `[start:stop:step]`, re-drilled in the 3 Nov notebook Ex. 1 and 2. Source: python/method_drills/2026-11-02-method_drill.ipynb (coach, standing authority)


- - -

2026-11-03 · P3 · python/testing · Blank-file drill 3 Nov (`C:\capstone\Blank file drill`, about 30 min by file times 13:23 to 13:52, imports and `TestClient(app)` / `client.post(json=)` written without lookups per his word): `tests/test_main.py` mutates the shared module-level dict (`VALID_RUNBOOK["impact"] = "High"`) inside a test, so any later test in the file using that dict gets the bad value (test_model.py used `.copy()` correctly); the helper `send_post_request` asserts 200 but is never called, so there is NO passing POST test; the failing test is named `test_create_runbook`; the route returns 200 where a create should return 201 (`status_code=201`, same gap as the 1 Nov drill); no test for the empty-title rule. Fix: copy the dict per test (or a fixture), add a passing POST test asserting 201, one test per rule, rename tests by what they check. Habit fix: before stopping a drill, read the spec line by line and tick each item against the files (route 201, one pass, one fail per rule) and run `ruff check .`. Source: C:\capstone\Blank file drill (coach read the files, standing authority)

- - -

2026-11-03 · P2 · DSA-stack · Evaluate RPN `-r1` solved WITH HELP for the second day running (20 min before the video; second "with help" on this problem): draft 1 pushed the raw string (`stack.append(token)`, no `int()`) and had no `else` joining the number case to the operator case, so a number token also fell into the pop block; draft 2 added a `len(stack) > 2` guard before the pop, which is wrong (an operator always has 2 operands, the guard skips valid steps); Section 6 left blank. Final code is correct (`int(token)` on push, `else` branch, `int(a / b)` for `/`). Fix: if the token is an operator pop `b` then `a`, apply, push the result; otherwise push `int(token)`; no length guard. Habit fix: write that 3-line skeleton in Section 2 before the code and dry-run `["2","1","+","3","*"]` on paper; `-r2` on a blank file Wed. Source: dsa/Week-06_Nov-02_to_Nov-08/2026-11-03-evaluate-rpn-r1.md (coach, standing authority)

- - -

2026-11-03 · P3 · DSA-monotonic-stack · Daily Temperatures `-a1` solved with help (his word: used the lesson skeleton from the start, time before video 0 min), attempt file, adds 0. Section 2 describes a right-to-left pass but the code is a left-to-right pass (approach and code do not match, same pattern as the 29 Oct LRCR entry); Section 3 left as O(?)/O(?) (real: O(n) time, O(n) space, each index is pushed and popped once); Section 4 says "none" (real cases: one day, strictly falling temperatures, all equal so the test is `>` not `>=`); the stack holds `(temp, index)` pairs, so the todo question "why indexes and not temperatures" is still unanswered. Fix: the stack only needs the index, `temperatures[i]` gives the temp. Habit fix: write Section 2 from the idea in your own words, name why only the index is stored, fill Section 3 and 4 before the code; `-r1` Wed on a blank file. Source: dsa/Week-06_Nov-02_to_Nov-08/2026-11-03-daily-temperatures-a1.md (coach, standing authority)

- - -

2026-11-03 · P3 · python/sets · Method drill 3 Nov Ex. 6 (his notebook note: 1 fix, 1 lookup, 15 min): had to look up how to get the items two sets have in common (`set(a) & set(b)` or `.intersection`). Fix: convert both lists to sets, use `&`, sort the result. Habit fix: re-drill set operators `&`, `|`, `-` in the Thu notebook before anything else. Source: python/method_drills/2026-11-03-method_drill.ipynb (his note, logged by coach, standing authority)

- - -

2026-11-03 · P3 · python/stack-peek · Method drill 3 Nov Ex. 3 (top of the stack): looped over the WHOLE stack and printed `True` after the loop, so it prints the wrong answer when the top day is warmer and when the stack is empty; it only matched the Expected line because of the data. Ex. 1 (rank): no branch for "not in the list", so a missing item prints nothing instead of `0`. His note counted 1 fix (Ex. 6), both of these were missed. Fix: peek with `stack[-1]` behind `if stack and ...`; handle the missing case first. Habit fix: test each drill answer on the edge case in the prompt, not only the one Expected line; re-drilled in the 4 Nov notebook Ex. 2 and 3. Source: python/method_drills/2026-11-03-method_drill.ipynb (coach, standing authority)

- - -

2026-11-04 · P3 · DSA-process · Four retry files (RPN `-r2`, Daily Temperatures `-r1`, Group Anagrams `-r2`, Is Subsequence `-r3`) were ticked "Solved clean" with Sections 1, 2 and 4 blank and time-before-video blank (RPN and Is Subsequence have Section 3 only, Daily Temperatures and Group Anagrams have none). Binary Search `-a1`, the NEW concept of the day, and LSWRC `-r2` were not touched, and the method drill was not started. His word: "just for today", sections come back tomorrow. Same habit as 7 to 10 Oct and the LRCR/Daily Temperatures approach-vs-code gaps, and the new problem got dodged while four known problems were ticked. Fix: write Sections 1 to 4 in your own words BEFORE any code, no exceptions, and do the new concept problem first, not last. Habit fix: Thu starts with Lesson 12 and Binary Search `-a1`, Section 2 written before the first line of code. Source: dsa/Week-06_Nov-02_to_Nov-08/2026-11-04-*.md (coach, standing authority)

- - -

2026-11-05 · P2 · DSA-binary-search · Binary Search `-a1`: first two drafts used `r = len(nums)` (off the end of the list) and `elif target in nums[l:mid]` to choose a side. That `in` scan is O(n) and slices a copy, so it is not binary search at all, and the second draft also had no `return -1` after the loop. Only after video/notes did he compare `nums[mid]` with `target`. File ticked "Solved with help", adds 0. Fix: `right = len(nums) - 1`, move `right = mid - 1` when `nums[mid] > target`, else `left = mid + 1`, `return -1` after the loop. Habit fix: in binary search never test membership, only compare the middle value with the target; read Lesson 12 before the first line of code. Source: dsa/Week-06_Nov-02_to_Nov-08/2026-11-04-binary-search-a1.md (coach, standing authority)

- - -

2026-11-05 · P3 · python-drill · 5 Nov method drill: Ex. 4 (move the right marker) left unanswered, the cell prints `I didn't understood the question`. Ex. 5 overwrote `cols` with `cols = 9%4` (wrong variable name, and 9 and 4 hard-coded instead of `mid % cols`); it printed the Expected line only by accident. Ex. 6 put `seen.add((3, "7"))` inside the `if`, so the add only happens when the pair was already there. His note said 1 fix needed (Ex. 4 only), 3 were wrong or missing. Same pattern as the 2 Nov drill (hard-coded values). Fix: `right = mid - 1`; `row = mid // cols`, `col = mid % cols`; add the pair outside the `if`. Habit fix: use the variable from the prompt, never retype its value; re-run with a different input before ticking. Source: python/method_drills/2026-11-05-method_drill.ipynb (coach, standing authority)

- - -

2026-11-06 · P2 · DSA-binary-search · Search a 2D Matrix `-a1`: first two drafts moved the markers the wrong way (`left = mid-1`, `right = mid+1`) and the first draft never recalculated `mid`, `row` and `col` inside the loop, so it loops forever. He got the flat-index mapping right (`mid // cols`, `mid % cols`) but Section 2 says "compare with the last value of the row", which is a different approach from the code. Same marker-direction gap the 6 Nov method drill re-drilled that morning (Ex. 1 and 2 correct there), so it did not carry into the real problem. Section 4 says "none". File ticked "Solved with help", adds 0. Fix: `left = mid + 1` when the value is too small, `right = mid - 1` when too big, and recompute `mid` at the TOP of each loop pass, not at the bottom of each branch. Habit fix: move `mid`, `row`, `col` to the first lines inside the `while`; say in Section 2 which approach the code uses. Source: dsa/Week-06_Nov-02_to_Nov-08/2026-11-05-search-a-2d-matrix-a1.md (coach, standing authority)

- - -

2026-11-06 · P3 · DSA-sliding-window · Permutation in String `-r2`: first draft used `while right < len(s2)`, which skips the last window; the second draft fixed it to `<=`. Same off-by-one as 28 Oct. Section 2 says "sort the window" but the code uses `Counter`, and Section 3 says O(n) when `Counter(s1)` is rebuilt every pass and each window is compared in O(m), so it is O(n*m) (wrong complexity again, as on 28 Oct). Retention rep, ticked clean, adds 0. Fix: loop while `right <= len(s2)`; build `Counter(s1)` once before the loop; state the complexity as O(n*m) or use a rolling count for O(n). Habit fix: after the loop is written, test the last window by hand; compute complexity from the code, not from the idea. Source: dsa/Week-06_Nov-02_to_Nov-08/2026-11-06-permutation-in-string-r2.md (coach, standing authority)

- - -

2026-11-06 · P2 · DSA-two-pointers · 3Sum `-r3` (retention) NOT solved after five drafts, close to midnight and after four other problems. The code kept `pointer = 0` fixed for the whole run (the outer loop that moves the fixed number is missing), stored indexes instead of values in `result` at first, relied on `not in result` and a `continue` that loops forever, replaced the sort with `dict.fromkeys` (which breaks triplets like [-1,-1,2]), and has no duplicate skipping. Section 3 left as O(?). He wrote "my brain stopped braining", his word. This is a problem counted on 27 Oct that did not hold cold, and the hard retention item was done last in the night again. Fix: sort, `for i in range(len(nums))`, skip `i` when `nums[i] == nums[i-1]`, `left, right = i+1, len(nums)-1`, after a hit move both pointers and skip equal values. Habit fix: do the hardest retention first, not after four others; re-read Lesson 7 before the next try. Source: dsa/Week-06_Nov-02_to_Nov-08/2026-11-03-3sum-r3.md (coach, standing authority)

- - -

2026-11-09 · P3 · python-drill · Mon 9 Nov method drill Ex. 6 (skip a repeated number): the first cell had `if i == 0` / `elif nums[i] == nums[i-1]` and no `else`, so `i = 4` printed nothing instead of `False`; he fixed it in a third cell, not labelled "Attempt 2", and reported 0 fixes. Fix: every yes/no check prints in both branches, add `else: print(False)`; a corrected rerun counts as a fix. Habit fix: run every case named in the prompt before moving on, and log the fix. Source: python/method_drills/2026-11-09-method_drill.ipynb (coach, standing authority)

- - -

2026-11-10 · P2 · DSA-binary-search · Search a 2D Matrix `-r1`: the final code recomputes `mid`, `row` and `col` each round (the Mon/Fri fix held) but moves the bounds with `r -= 1` and `l += 1` instead of `r = mid - 1` and `l = mid + 1`. It returns the right answer, but it is a linear scan, so the real time is O(m*n), not the O(log(m*n)) written in Section 3. The same slip shows up in drill Ex. 6 the same day, and the Fri 6 Nov `-a1` moved the markers the wrong way. Not counted toward the 110 until redone. Fix: after the comparison, set `r = mid - 1` or `l = mid + 1`, never `-= 1` / `+= 1`. Habit fix: write the exact bound move in Section 2 before coding, and work the complexity out from the code, not from the idea. Source: dsa/Week-07_Nov-09_to_Nov-15/2026-11-10-search-a-2d-matrix-r1.md (coach, standing authority)

- - -

2026-11-10 · P3 · python-drill · Tue 10 Nov method drill Ex. 6: `mid = right+left//2` runs `//` before `+`, so it prints `6, 5, 4` instead of the expected `3, 5, 4`; the bounds also moved with `left += 1` / `right -= 1` instead of `mid + 1` / `mid - 1`. His note reported 1 fix (the missing `break`) and did not mention the wrong output. Fix: `mid = (left + right) // 2`, and compare the printed output with the expected line in the prompt. Habit fix: check the printed output against "Expected" before writing the fix count. Source: python/method_drills/2026-11-10-method_drill.ipynb (coach, standing authority)

- - -

2026-11-12 · P3 · DSA-binary-search · Find Min in Rotated Sorted Array `-r1`: the code is correct (`l < r`, compare `nums[mid]` with `nums[r]`, `l = mid + 1` / `r = mid`, `return nums[l]`), but the Section 4 edge-case line says that on a not-rotated array "left will become mid+1". It is the other way round: on a sorted array `nums[mid] <= nums[r]` every round, so `r = mid` runs and the right edge walks down to index 0. Single-element answer was right (loop never starts). Fix: trace `[1,2,3,4,5]` by hand: mid=2, 3 > 5 is false, so `r = mid`. Habit fix: for each edge case in Section 4, run the example through the loop on paper before writing which pointer moves. Source: dsa/Week-07_Nov-09_to_Nov-15/2026-11-11-find-min-in-rotated-sorted-array-r1.md (coach, standing authority)

- - -

2026-11-14 · P2 · python-api-drill · Weekly blank-file drill (`Task` model + `POST /tasks`), NOT finished, redo owed: `add_task(data)` has no type hint, so FastAPI treats `data` as a required query parameter and never reads the JSON body (422); `Task.model_validate(**data)` is wrong, `model_validate` takes the dict, not keyword arguments (TypeError); no `status_code=201`; no `GET /tasks/{id}` and no tests at all; the field is `task_priority` where the spec says `priority`. Fix: `def add_task(task: Task)` (FastAPI validates the body itself), `@app.post("/tasks", status_code=201)`, store tasks in a dict, GET raises `HTTPException(404)`. Habit fix: type the body with the model instead of validating by hand. Source: blank file drill/14-11/api/main.py and model.py (coach, standing authority, he said 'add the bugs' Sat night)

- - -

2026-11-14 · P3 · DSA-binary-search · Search in Rotated Sorted Array `-r1`: the first draft in Section 5 used `while l < r` and `nums[l] < nums[mid]`; with `l < r` a one-element list never enters the loop and returns -1, and `<` misreads a two-element window as 'right half sorted'. He fixed both himself (`l <= r`, `<=`). The final code is correct and counted, but it mixes the two loop styles: `l <= r` with `r = mid` works here only because the left-sorted branch ends with `l = mid + 1` when `l == r`; the clean form is `r = mid - 1`. Habit fix: `while l <= r` goes with `mid ± 1`, `while l < r` goes with `r = mid`; do not mix them. Source: dsa/Week-07_Nov-09_to_Nov-15/2026-11-14-search-in-rotated-sorted-array-r1.md (coach, standing authority)

- - -

2026-11-16 · P1 · python-api-drill · Mon 16 Nov blank-file redo (22 min, 1 lookup): `post_task(data)` has no type hint, so FastAPI reads `data` as a query parameter and never reads the JSON body. THE SAME BUG as Sat 14 Nov (second time in 3 days). Also no `status_code=201` on the decorator, and `Task.model_validate(data)` inside the function is redundant because FastAPI already validates a body typed with the model. Fix: `@app.post("/tasks", status_code=201)` and `def post_task(task: Task) -> Task`. Habit fix: the rule is 'the parameter type IS the body'; the first thing written in any POST endpoint is `name: Model`. Source: blank file drill/16-11/api/main.py (coach, standing authority, he said 'add the failures' Mon night)

- - -

2026-11-16 · P1 · python-api-drill · `GET /tasks/{id}`: `return 404` sends HTTP 200 with the number 404 in the body, `if id:` is always true for any id, and there is no storage to look the task up in (`return # i don't know`). Fix: keep tasks in a dict (`tasks: dict[int, Task] = {}`, POST saves under a new id), then `if task_id not in tasks: raise HTTPException(status_code=404, detail="Task not found")`. Habit fix: errors in FastAPI are RAISED as `HTTPException`, never returned. Source: blank file drill/16-11/api/main.py (coach, standing authority, he said 'add the failures' Mon night)

- - -

2026-11-16 · P1 · python-pydantic · `status_code : code` with `code = 201`: 201 is a value, not a type, so importing `api/model.py` raises `PydanticSchemaGenerationError: Unable to generate pydantic-core schema for 201` and every test fails at collection (verified by running it). It also mixes an HTTP status code into the data model; a status code belongs on the endpoint, not in the Task. Second slip in the same file: fields are `task_title` / `task_priority` where the spec says `title` / `priority` (same as 14 Nov). Fix: remove `status_code` from `Task`; fields `title: str = Field(min_length=3, max_length=50)`, `priority: int = Field(ge=1, le=5)`, `due_date: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")`. Habit fix: copy the field names from the spec word for word, then `python -c "import api.model"` before writing any test. Source: blank file drill/16-11/api/model.py (coach, standing authority, he said 'add the failures' Mon night)

- - -

2026-11-16 · P1 · python-pytest · `tests/test_main.py` cannot run at all: `from fastapi.utils import TestClient` (it is `from fastapi.testclient import TestClient`); `testclient(app)` calls itself (infinite recursion) and is not a fixture; `@fixture` is not imported (`pytest.fixture`) and sits on an assignment line (SyntaxError); `with ValidationError:` is not how a test asserts a failure; the `with` blocks contain only comments (IndentationError); fixture argument typo `testsclient`. No 404 test and no 422 test written. Fix: `client = TestClient(app)` at module level (or inside a `@pytest.fixture`), `response = client.post("/tasks", json={...})`, `assert response.status_code == 422`; for 404, `assert client.get("/tasks/999").status_code == 404`. Habit fix: through `TestClient` a bad request is an HTTP 422 response you check with `status_code`, not an exception. Source: blank file drill/16-11/tests/test_main.py (coach, standing authority, he said 'add the failures' Mon night)

- - -

2026-11-16 · P1 · python-pytest · `tests/test_model.py`: `"due_date":2026-11-16` has no quotes, so Python does integer subtraction (2026-11-16 = 1999), and `assert answer.due_date == 2026-11-16` compares with 1999; the happy test also asserts `status_code == 201` on the model (that field should not exist). Only the happy test exists; the three failing-correctly tests (title too short, priority 6, bad date) are missing, and `pytest` is never imported. Fix: dates are strings, `"2026-11-16"`; failing tests use `with pytest.raises(ValidationError): Task(**{**valid, "priority": 6})`. Habit fix: write the failing test for each rule right after writing the rule, and run `pytest` after every file, not at the end. Source: blank file drill/16-11/tests/test_model.py (coach, standing authority, he said 'add the failures' Mon night)
2026-11-16 · P3 · DSA-binary-search · Koko Eating Bananas `-r1` first draft (solved WITH HELP): moved the bound the wrong way (`l = mid + 1` when `hours <= h`, should be `r = mid - 1`), used `r -= 1` (linear scan, not halving), counted only `hours == h` as valid (any `hours <= h` is valid), and stored `result = l` instead of `result = mid`. Fix: `if hours <= h: result = mid; r = mid - 1 else: l = mid + 1`. Habit fix (his own words): say the logic aloud and dry-run on paper before asking for help; same bound-move slip as 2D Matrix (9-10 Nov). Source: dsa Week-08 koko `-r1` file (coach, standing authority)
2026-11-19 · P1 · pydantic-model · blank-file drill `api/model.py`: wrote `task_id: str = Field(ge=3, le=50)`; `ge`/`le` are number limits and do not apply to a `str` (pydantic rejects it) → for string length use `Field(min_length=3, max_length=50)`; use `ge`/`le` only on `int`/`float` fields like `task_priority`. Found by the coach reading the file, confirmed by Hemasai: valid bug.
2026-11-19 · P1 · python-pytest · blank-file drill `tests/test_model.py`: unquoted dates `"due_date":2026-11-16` and `2026-32-33` again (Python does integer math, so the value is 1999, not a date string; `2026-32-33` is invalid syntax); same bug as 16 Nov, so it is a REPEAT → write dates as strings (`"2026-11-16"`), run `pytest` after each file and read the first error.
2026-11-20 · P2 · python-pytest · blank-file drill `tests/test_main.py`: every test calls `client(app)` directly instead of receiving `client` as a parameter → pytest "Fixture 'client' called directly" (4 failed). The `valid_data` fixture is also used as `json=valid_data` without being requested, so the test would send a function object, not a dict. Fix: `def test_post_valid(client, valid_data):`; pytest builds fixtures and hands them in by parameter name, you never call them. Found by running `python -m pytest -q` himself.
2026-11-20 · P2 · fastapi-test · `tests/test_main.py`: `fclient.post(...)` result thrown away, then `fclient.status_code` asserted. The `TestClient` has no `status_code`; the response object does. Fix: `response = client.post("/tasks", json=valid_data)` then `assert response.status_code == 201` and `response.json()`; same for every `get`.
2026-11-20 · P2 · fastapi-test · `test_post_invalid` asserts 404. A body that breaks the model gives HTTP 422; 404 is for a resource that is not there. REPEAT of the 16 Nov entry (bad request is a 422 response you check with `status_code`). Fix: `assert response.status_code == 422`. Habit: write the expected status code from the rule before writing the test.
2026-11-20 · P1 · python-pytest · `tests/test_model.py::test_neg`: five `Task.model_validate` calls sit inside ONE `with pytest.raises(ValidationError):` block. The first call raises, the block exits, and the other four never run, so the test passes while proving 1 of 5 rules (false green; the run showed 2 passed). Fix: one `with pytest.raises(...)` per call, or `@pytest.mark.parametrize`. Habit: a passing test only counts if you break the rule on purpose and see it fail.
2026-11-20 · P2 · pydantic-model · blank-file drill `api/model.py` (found by the coach reading the files, fixed by him before running): a stray required field `task: str` that is not in the spec would make every request without it fail with 422, plus 3 unused imports (`Annotated`, `Literal`, `StringConstraints`); `tests/test_main.py` also had the wrong `TestClient` import (`fastapi.utils`) and a self-calling fixture, a REPEAT of 14 and 16 Nov. Fix: model has exactly the spec fields; `from fastapi.testclient import TestClient`.
2026-11-20 · P3 · DSA-linked-list · Reverse Linked List `-a1` Section 3 says Space O(n). The loop only re-points `next` on the existing nodes and keeps 3 variables (`prev`, `cur`, `nxt`), so extra space is O(1); time O(n) was right. Fix: say what is stored: no new nodes, so O(1). Habit: write the complexity from what the code allocates, not from the input size.
2026-11-20 · P3 · DSA-binary-search · Time Based Key-Value Store `-r1` Section 3 says Space O(1). `set` appends every (timestamp, value) pair to a list per key, so the store grows with the number of calls: space O(n); `get` O(log n) was right. Also could not think of the `get` method without help (video/notes), so not counted. Fix: name what grows (the lists) before writing the space line.
2026-11-20 · P3 · python-drill · method drill ex. 6 (iii): split `line = "x, y ,z"` on commas and strip each was left out (stopped after 17 min). Fix: `[part.strip() for part in line.split(",")]`. Habit: finish the last sub-part before closing the notebook, or write 'not done' in the cell.
2026-11-22 · P1 · fastapi · blank-file drill `api/main.py`: `def get_note(id)` had no type hint, so FastAPI passes the path value as a str, while `NOTES` keys are int, so `GET /notes/1` after a `POST` always returned 404. All 4 tests were green because no test did POST then GET (found by the coach with a probe, fixed by him in 3 min with `id: int`). Repeat of 19 Nov (dict key int vs GET str). Fix: type the path parameter the same as the dict key, and always add one POST-then-GET test. Habit: green tests only count if one test covers the happy path end to end.
2026-11-22 · P3 · python-test · blank-file drill `tests/test_main.py::test_valid` did not check the 201 status (only the JSON body), so the spec line "POST returns 201" was untested. Fix: `assert res.status_code == 201`. Habit: one assert per line of the spec.
2026-11-25 · P3 · DSA-two-pointers · Trapping Rain Water `-r1` first draft: `left_max[i] == max(...)` and `right_max[i] == max(...)` used `==` (a comparison that does nothing) instead of `=`, so both arrays stayed all zeros. Fix: `=` to assign; read the line aloud ("set", not "equals") before running.
2026-11-25 · P3 · DSA-two-pointers · Trapping Rain Water `-r1` first draft: `total += sum(min(left_max[i], right_max[i]) - height[i])` called `sum()` on one number, which raises TypeError. Fix: `total += min(...) - height[i]`; `sum()` is for a list, a single cell needs no `sum`.
2026-11-25 · P3 · DSA-two-pointers · Trapping Rain Water `-r1` first draft: right-side max slice `height[n-1:i:-1]` was wrong (it walks backwards and stops before `i`, so the max does not include the bar at `i`, and it is the wrong shape for a suffix max). Fixed by him in the second draft to `height[i:n]`. Fix: for a suffix max, write the range with `i` included, and test it on a 3-element list by hand. Also: Section 2 could not be written without the Notion lesson (knowledge gap, not counted as a bug).
- - -
2026-11-26 · P3 · DSA-two-pointers · Container With Most Water cold #3 first draft: area was `min(heights[l:r]) * len(heights[l:r])` (the smallest bar anywhere between the pointers times the slice length), not the shorter of the TWO END bars times the distance `r - l`; also O(n) work inside an O(n) loop. Fixed after reading the Notion notes to `min(heights[l], heights[r]) * (r - l)`. Fix: the container is only its two walls, so the area is the shorter wall times the gap; write the formula in Section 2 before code. Source: coach read of the file (standing authority).
- - -
2026-11-28 · P2 · DSA-string-encoding · Encode and Decode Strings cold #5 decode, first draft (not finished): read the length with `int(s[p-1])`, which only works for 1-digit lengths (a 10+ char word breaks it); `l`, `r`, `p` never move forward after a word, so the outer `while r < len(s)` loops forever; no `return res`. Fix: after `#`, read ALL digits before it, jump the pointer to `start + length`, return `res`; test with a 12-char word and an empty string. Source: coach read of the file (standing authority).
- - -
2026-11-28 · P3 · DSA-string-encoding · Encode and Decode Strings cold #5: `res.append[word]` (square brackets, a method is called with parentheses). Fix: `res.append(word)`. Source: coach read of the file (standing authority).
- - -
2026-12-01 · P2 · DSA-two-pointers · 3Sum retry: set `l` and `r` once outside the `for` and checked one pair per `i`, so `i` moved after every comparison and later `i` got stale `l`/`r`. Fix: set `l = i + 1`, `r = n - 1` inside the `for`, and scan with `while l < r`. Source: his own file, he approved logging.
- - -
2026-12-03 · P2 · graph-node · retrieve_node returned {"ids": ...} but the TicketState field is `retrieved_chunks`; the tests asserted the same wrong key, so they were green and copied the bug. Fix: return {"retrieved_chunks": ids}, and add `assert_keys_are_state_fields(out)` (keys must be a subset of `TicketState.__annotations__`) to every node test; sanity-checked by renaming the key to "IDZ", the helper failed as intended. Source: coach read of the commit, standing authority (commit 0f018dc).
