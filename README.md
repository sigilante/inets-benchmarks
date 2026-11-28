# inets-benchmarks

Interaction nets with known results, for checking and timing engines that reduce them. Each
row is a table of rules, a net, how to reduce it, and what the result must be: why the run
stops, how many interactions it takes, and the net that is left. Rows come from the
literature where possible, each keyed to the page and figure it is taken from.

The engine checked today is [inets](https://github.com/sigilante/inets) (0.1.3 or later,
below 0.2). `bench/nettext.py` uses two of its internals (the tokenizer and the kind of a
free port's node), so a new inets release may need it changed.

## Families

| family | what it is | rows | source |
|---|---|---:|---|
| [L90](#family-l90-lafonts-interaction-nets-1990) | The systems and example nets of Lafont's first paper: unary arithmetic, lists, the turnstile, difference-lists, Polish parsing; vicious circles | 13 | Lafont, *Interaction Nets*, POPL 1990 |

## Usage

    pip install -r requirements.txt
    python3 -m bench.check          # every family; exits 1 on any failure
    python3 -m bench.check L90      # one family

## Layout

- `tables/<family>/*.rules`: the interaction systems, in the inets table format. Comments
  quote each rule as the source prints it.
- `manifests/<family>.jsonl`: one row per line.
- `bench/nettext.py`: nets as text (below), and a check that two nets are the same up to the
  numbering of their nodes.
- `bench/check.py`: runs every row and compares it with what is expected.
- `docs/`: transcriptions of the sources, with every uncertain reading marked.

## A row

```json
{"id": "l90.add.2+1", "family": "L90", "table": "lafont1990/arith.rules",
 "net": "Add (one z) = S (S (0)); one = S (0)",
 "expect": {"reason": "normal", "interactions": 3, "net": "z = S (S (S (0)))"},
 "expect_src": {"net": "hand", "interactions": "hand: ..."},
 "source": {"paper": "Lafont, Interaction Nets, POPL 1990", "page": 97, "figure": "..."},
 "note": "2 + 1."}
```

- **`net`** is written as equations between ports, as on the right-hand side of a rule.
  `Add (one z)` is an agent and stands for its principal port, with its auxiliary ports in
  brackets in the table's order. A name used twice is a wire, and a name used once is a
  free port. `y = x`, with each name used nowhere else, is two free ports joined to each
  other. A name used more than twice is refused, and a name that is also an agent's is read
  as the agent. A name is a letter or `_` followed by letters, digits, `_` or `.`; there
  are no primes, so the paper's `y'` and `y''` are written `y1` and `y2`.
- **`schedule`** is `stack` (the default), `queue`, `random`, `rounds`, or `need PORT`:
  reduction by need for the free port named PORT, in a table with signs. **`cap`** stops a run
  after that many interactions; it defaults to 1,000,000.
- **`expect`** may hold any of these:
  - `reason`: why the run stops, as inets reports it (`normal`, `wanted`, `interactions`);
  - `interactions`;
  - `counts`: interactions by the `count` names of the table's rules;
  - `net`: the net left, in the same text form, compared up to the numbering of its nodes.

  Fields left out are not checked.
- **`expect_src`** says where an expectation comes from. Each value begins with one of
  these words, and may go on, after a colon, to say how:
  - `paper`: printed or drawn in the source;
  - `hand`: worked out by hand;
  - `inets`: a fact about inets's representation, said where it differs from the paper.

  A field of `expect` with no entry here was worked out by hand from the rules.

## Family L90: Lafont's *Interaction Nets* (1990)

Yves Lafont, "Interaction Nets", POPL 1990, pp. 95–108 (doi:10.1145/96709.96718). The paper
is not included. `docs/lafont1990-catalogue.md` transcribes every system, rule and example
net in it, with page and figure. Five tables:

| table | agents | figures |
|---|---|---|
| `arith.rules` | 0, S, Add, Mult, Dupl, Erase, Max, Aux | 1, 2, 8 |
| `lists.rules` | P, O, L, Cons, Nil, Append | pp. 95–96, 9 |
| `turnstile.rules` | Turn, Stile | 3 |
| `difflists.rules` | P, O, L, Cons, Nil, Diff, D_append, Open | 4, 10 |
| `parse.rules` | plus, one, Plus, One, Parse | 5, 11 |

Signs are the paper's polarities: `+` for an output port, `-` for an input. Auxiliary ports
follow the order of the paper's `symbol` declarations (figures 8–11). In some figures the
ports are drawn in another order: Add's result is drawn on top, for instance, but declared
second. The turnstile has no types in the paper, so its table has no signs. The table
reader does not take `+` and `1` as agent names in rules, so the parser's stream symbols
are `plus` and `one`.

`inets check` reports missing rules for some pairs:
- `lists.rules`: Append meeting an atom;
- `difflists.rules`: D_append and Open meeting a list, an atom or Nil;
- `parse.rules`: Parse meeting a tree.

The paper's types rule these pairs out, and inets's signs do not see types. The turnstile
has no types, and has no rule for two Turns or two Stiles; the paper gives none.

Rows from the paper's own examples:
- **`l90.turnstile`**: figure 3's infinite computation. After 1,000 steps the net is the one
  it began as.
- **`l90.popl`**: figure 4's POP ++ L on difference-lists, in the two steps the paper states.
- **`l90.parse`**: figure 5's parse of `+ 1 1 x`.
- **`l90.vicious`**: the vicious circle that appears on p. 102, when Append's result is fed
  back to its own input. It ends as a ring of three Cons with no active pair.
- **`l90.loop`**: the degenerate case on p. 102. The paper draws a closed loop of bare wire;
  inets keeps no wire without agents, so the result is the empty net.

The other rows are nets of our own over the paper's tables, with results worked by hand:
- 2 + 1, 2 × 2 and 0 × 2 (the unused argument is erased);
- 2 × 2 by need. It stops once the result is whole and leaves the discarded copy unerased.
- max(2, 1) and max(1, 2);
- [P, O] ++ [L];
- `+ + 1 1 1 x`.
