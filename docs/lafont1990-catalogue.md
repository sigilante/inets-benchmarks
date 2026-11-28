# Lafont 1990, "Interaction Nets": catalogue of systems, rules and example nets

Source: Yves Lafont, "Interaction Nets", POPL 1990, pp. 95-108, ACM 089791-343-4/90/0001/0095.
doi:10.1145/96709.96718. The paper is not included here. In the scan, PDF page N is printed page 94+N.
Transcribed 2026-11-28 from the page images (rendered at 250 dpi), checked against `pdftotext` OCR;
the rules in figures 8-11 were checked a second time against the paper when the tables in
`tables/lafont1990/` were written.
The OCR text is unreliable for the figures and the program text, so every rule below was read from
the image.

## Conventions used in this catalogue

- **Location.** "PDF p.N / printed p.M" plus the figure caption exactly as printed (lower-case
  after the colon, as in the paper), or the section and position when the item has no caption.
- **Rule form.**
  ```
  rule A (a1 a2 ...) >< B (b1 b2 ...)
    => eq; eq; ...
  ```
  The names in parentheses are the auxiliary ports. A right-hand side equation `p = Agent (q r)`
  means that the new agent's principal port is joined to `p` and its auxiliary ports to `q`, `r`.
  `p = q` is a bare wire. A name that occurs twice in the right-hand side only is an internal wire.
  `=>` with nothing after it erases both agents. Nullary agents are written `Agent ()`.
  For each rule I also quote the paper's own concrete syntax (`A [..] )( B [..]`), copied from the
  image. The paper writes the constructor on the left of `)(`, and I keep that side order.
- **Auxiliary port order.** The pictorial figures (1, 2, 3, 4, 5) draw ports above, beside and below
  the agent, so left-to-right order in the drawing is often ambiguous (for example, Add's result `z`
  is drawn on top and its argument `y` lower right). The paper fixes the order itself, in the
  `symbol` declarations and the bracket syntax of figures 8-11 ("For each symbol, the type of its
  principal port is given first", p.104), and in the "principal ports up, auxiliary ones down"
  drawing on p.104, whose left-to-right order matches the declaration. **I use the declaration
  order throughout**, and I say where it differs from the drawn position. Turn and Stile have no
  declaration. Turn has a single auxiliary port, so its order is trivial.
- **Polarity.** `T+` = output, `T-` = input (p.100: "ports must be typed as input (T-) or
  output (T+)"). A constructor has a positive principal port, a destructor a negative one.
- **Partitions** (p.102, figure 6, section 3): `{a, b}` marks auxiliary ports in one class;
  separate ports are singleton classes ("discrete"); `{}` is a single empty class (Erase).
- **Free-port names** are the paper's where the figure prints them. Where a figure leaves a port
  unnamed I invent a name and say so.
- The name `0` (digit zero, nat) differs from `O` (letter O, atom). Agent names `+` and `1`
  (figure 11) are symbols, not numerals.

---

## System 1: lists and Append

### Where
- PDF p.1 / printed p.95, right column, untitled drawings after "We shall consider rewrite rules :"
  (Append-Cons and Append-Nil, no principal-port arrows yet). Bottom of the left column: port
  pictures of Cons, Nil and Append. Bottom of the right column: the same with principal ports marked.
- PDF p.2 / printed p.96, left column: the same two rules, with principal ports marked, after
  "Indeed the rules for append satisfy our constraint:".
- PDF p.6 / printed p.100, section 2: typed port pictures "list+ / atom- list-" (Cons),
  "list+" (Nil), "list+ / list- list-" (Append).
- PDF p.10 / printed p.104, section 3: the symbol declaration, a redrawing of Append-Cons
  ("We join variables between left and right members:", "Putting principal ports up and auxiliary
  ones down, we obtain two trees with links between leafs:"), and its concrete syntax.
- PDF p.12 / printed p.106, "Figure 9: lists" (the program text).

### Agents (figure 9)
```
type   atom, list
symbol P : atom+
       O : atom+
       L : atom+
       Cons : list+ ; atom-, list-
       Nil : list+
       Append : list- ; list-, list+
```
| Agent  | aux arity | principal | aux ports (declaration order)       | partition (p.102 / fig 6) |
|--------|-----------|-----------|-------------------------------------|---------------------------|
| P      | 0         | atom+     | -                                   | -                         |
| O      | 0         | atom+     | -                                   | -                         |
| L      | 0         | atom+     | -                                   | -                         |
| Cons   | 2         | list+     | `x` atom- (head), `u` list- (tail)  | discrete (p.102)          |
| Nil    | 0         | list+     | -                                   | -                         |
| Append | 2         | list-     | `v` list- (2nd argument), `w` list+ (result) | discrete (fig 6)  |

Drawn positions (p.95-96): Append's result `w` is on top, its principal port lower left (to the
first list), `v` lower right. Cons's principal port is on top, `x` lower left, `u` lower right.
UNSURE: the atom named `O` in figure 9 is rendered in a sans font, and in figures 4 and 6 it is
drawn in a circle much like the digit `0` of figure 8. I read it as the letter O, because figure 4
spells P, O, P, L (= "POPL").
P, O and L take part in no rule: they connect only to Cons's `x` port.

### Rules
R1.1, Append-Cons (p.95, p.96, p.104, fig 9):
```
rule Cons (x u) >< Append (v w)
  => w = Cons (x t); u = Append (v t)
```
Paper: `Cons [x, Append(v, t)]  )(  Append [v, Cons(x, t)]` (fig 9, and p.104 with the same names).
The drawing on p.96: on the right, `w` is joined to a new Cons whose left port is `x` and whose right port leads to a new
Append. The new Append's principal port points down to `u`, and its other port is `v`. The paper's
picture names the new internal wire `t` only in the p.104 redrawing.

R1.2, Append-Nil (p.95, p.96, fig 9):
```
rule Nil () >< Append (v w)
  => w = v
```
Paper: `Nil  )(  Append [v, v]`.

### Example nets
None for this system alone; see Examples E4 and E5 (vicious circles), which use these rules.

---

## System 2: unary arithmetic (0, S, Add, Mult, Dupl, Erase, Max, Aux)

### Where
- PDF p.3 / printed p.97, "Figure 1: explicit duplication and erasing for unary multiplication"
  (8 boxed rules: Add-0, Add-S, Mult-0, Mult-S, Dupl-0, Dupl-S, Erase-0, Erase-S).
- PDF p.4 / printed p.98, "Figure 2: extra symbol for unary maximum" (4 boxed rules: Max-0,
  Max-S, Aux-0, Aux-S).
- PDF p.11 / printed p.105, "Figure 8: unary arithmetics" (program text: all 12 rules).
- Section 3, PDF p.10 / printed p.104: `symbol Dupl : nat- ; {nat+, nat+}` and `Erase : nat- ; {}`
  as the example of non-discrete partitions ("specified by means of curly brackets").
- Appendix, PDF p.13 / printed p.107: sequent rules for Dupl and Erase (see the linear logic
  section below).

### Agents (figure 8, verbatim)
```
type   nat
symbol 0 : nat+
       S : nat+ ; nat-
       Add : nat- ; nat-, nat+
       Mult : nat- ; nat-, nat+
       Dupl : nat- ; {nat+, nat+}
       Erase : nat- ; {}
       Max : nat- ; nat-, nat+
       Aux : nat- ; nat-, nat+
```
UNSURE: figure 8 has a speck between `Add` and `:` ("Add .: nat-"), and the `-` after `Erase : nat`
is faint. I read both as above (consistent with figure 1 and p.104).

| Agent | aux arity | principal | aux ports (declaration order; names from figs 1-2) | partition |
|-------|-----------|-----------|-----------------------------------------------------|-----------|
| 0     | 0 | nat+ | - | - |
| S     | 1 | nat+ | `x` nat- (predecessor) | discrete (fig 6) |
| Add   | 2 | nat- | `y` nat- (2nd argument), `z` nat+ (result) | discrete (fig 6) |
| Mult  | 2 | nat- | `y` nat- (2nd argument), `z` nat+ (result) | discrete (fig 6) |
| Dupl  | 2 | nat- | `y'` nat+, `y''` nat+ (the two copies) | one class {y', y''} (p.102, p.104) |
| Erase | 0 | nat- | - | one empty class {} (p.102, p.104) |
| Max   | 2 | nat- | `y` nat- (2nd argument), `z` nat+ (result) | discrete (fig 6) |
| Aux   | 2 | nat- | `x` nat- , `z` nat+ (result) | discrete (fig 6) |

Drawn positions: Add, Mult and Max have the principal port lower left, `z` on top and `y` lower
right. Aux (fig 2, fig 6) has the principal port **lower right**, `x` lower left and `z` on top.
Dupl has its principal port at the bottom and `y'`, `y''` on top, left to right.
In figure 1 an arrowhead on Erase's single port marks it as principal. Erase has no auxiliary port.
Add, Mult and Max take the first argument on the principal port.

### Rules (figure 1 + figure 2 drawings, figure 8 text)
R2.1, Add-0 (fig 1, top left):
```
rule 0 () >< Add (y z)
  => z = y
```
Paper: `0  )(  Add [y, y]`.

R2.2, Add-S (fig 1, top right):
```
rule S (x) >< Add (y z)
  => z = S (t); x = Add (y t)
```
Paper: `S [Add(y, t)]  )(  Add [y, S(t)]`. Drawing: `z` is joined to S (arrow up), S's port to
the new Add's top port, and the new Add's principal port to `x`, with `y` lower right.

R2.3, Mult-0 (fig 1, second row left):
```
rule 0 () >< Mult (y z)
  => z = 0 (); y = Erase ()
```
Paper: `0  )(  Mult [Erase, 0]`.

R2.4, Mult-S (fig 1, second row right):
```
rule S (x) >< Mult (y z)
  => x = Mult (y' w); w = Add (y'' z); y = Dupl (y' y'')
```
Paper: `S [Mult(y', Add(y'', z))]  )(  Mult [Dupl(y', y''), z]`.
Drawing: Add on top, joined to `z` by its top port. Add's principal port points down to the new
Mult's top (result) port. The new Mult's principal port goes to `x`, and its right port to Dupl's
left port. Add's right port goes to Dupl's right port, and Dupl's principal port to `y`. The
drawing agrees with the text: the Dupl copy `y'` feeds Mult and `y''` feeds Add.

R2.5, Dupl-0 (fig 1, third row left):
```
rule 0 () >< Dupl (y' y'')
  => y' = 0 (); y'' = 0 ()
```
Paper: `0  )(  Dupl [0, 0]`.

R2.6, Dupl-S (fig 1, third row right):
```
rule S (x) >< Dupl (y' y'')
  => y' = S (x'); y'' = S (x''); x = Dupl (x' x'')
```
Paper: `S [Dupl(x', x'')]  )(  Dupl [S(x'), S(x'')]`. (The figure 1 drawing leaves the internal
wires unnamed. `x'` and `x''` come from figure 8.)

R2.7, Erase-0 (fig 1, bottom left):
```
rule 0 () >< Erase ()
  =>
```
Paper: `0  )(  Erase`.

R2.8, Erase-S (fig 1, bottom right):
```
rule S (x) >< Erase ()
  => x = Erase ()
```
Paper: `S [Erase]  )(  Erase`.

R2.9, Max-0 (fig 2, top left):
```
rule 0 () >< Max (y z)
  => z = y
```
Paper: `0  )(  Max [y, y]`.

R2.10, Max-S (fig 2, top right):
```
rule S (x) >< Max (y z)
  => y = Aux (x z)
```
Paper: `S [x]  )(  Max [Aux(x, z), z]`. Drawing: Aux with `z` on top, `x` lower left, and its
principal port (arrow down) to `y`.

R2.11, Aux-0 (fig 2, bottom left):
```
rule 0 () >< Aux (x z)
  => z = S (x)
```
Paper: `0  )(  Aux [x, S(x)]`.

R2.12, Aux-S (fig 2, bottom right; figure names S's port `y`):
```
rule S (y) >< Aux (x z)
  => z = S (t); x = Max (y t)
```
Paper: `S [y]  )(  Aux [Max(y, t), S(t)]`. Drawing: `z` is joined to S (arrow up), S's port to
Max's top port, Max's principal port (arrow down) to `x`, and Max's right port to `y`.

### Rejected (non-)rules for Max, p.96
PDF p.2 / printed p.96, left column, untitled: "But for example, unary maximum cannot be
expressed as follows:". These three drawings have **no principal-port arrows** and violate
condition 2 (binary interaction). They are not part of any system and are listed only as
negative examples. Names are the figure's:
```
N1:  Max with 0 on its lower-left port, y lower right, z on top   ->  z = y
N2:  Max with x lower left, 0 on its lower-right port, z on top   ->  z = x
N3:  Max with S(x) lower left and S(y) lower right, z on top      ->  z = S (m); m = Max (x y)
```
N3 has three agents on its left-hand side. The paper's text continues: "An extra symbol is needed
(figure 2). In other words, we have to choose which argument is looked first (local
sequentiality), and algorithms such as parallel or are excluded."

### Example nets
**None.** The paper shows no arithmetic computation (no 2+1, no 2*2 and the like). Figure 1 and
figure 2 contain rules only.

---

## System 3: turnstile (Turn, Stile)

### Where
PDF p.4 / printed p.98, "Figure 3: infinite computation with turnstile". It is cited in
section 1 under condition 4: "Even with this extra condition, termination is not ensured. The
simplest counterexample is the turnstile (figure 3)."

### Agents
No `symbol` declaration and no types are given.
| Agent | aux arity | ports as drawn |
|-------|-----------|----------------|
| Turn  | 1 | principal lower left (arrow down), auxiliary lower right (`x` in the rule) |
| Stile | 0 | principal on top (arrow up); no other port drawn |

UNSURE (minor): Stile's arity is read from the absence of any other line on its oval in all three
drawings, which is clear at 250 dpi.

### Rule
R3.1, Turn-Stile (fig 3, boxed):
```
rule Turn (x) >< Stile ()
  => x = Turn (s); s = Stile ()
```
Drawing: on the right, Turn's principal port (arrow down) is joined to `x`, and its auxiliary
port to a fresh Stile's principal port (arrow up). It is the same picture with Turn "turned".

### Example net
E1, turnstile loop (fig 3, right of the box). A closed net with no free ports:
```
Turn (s) = Stile (); s = Stile ()
```
Turn's principal port meets one Stile, and its auxiliary port holds a second Stile.
Paper's reduction: `->` gives the same picture again, then `-> ...`. The caption reads "infinite
computation". One application of R3.1 yields a net isomorphic to the start: the new Turn
faces the Stile that sat on the old auxiliary port, and a fresh Stile appears on its auxiliary
port.
Checkable: the net never reaches normal form; there is one active pair at every step; the agent
count stays at 3 (1 Turn, 2 Stile).
(My remark, not in the paper: the rule is typeable with one type `t` as `Stile : t+`,
`Turn : t- ; t-`, and then E1 is a simple net, so it is a typed, simple, non-terminating example.
This is consistent with the appendix: "our type system does not ensure termination".)

---

## System 4: difference-lists (Diff, D_append, Open) over lists

### Where
- PDF p.5 / printed p.99, "Figure 4: concatenation of difference-lists" (2 boxed rules + a
  3-net reduction sequence).
- PDF p.2 / printed p.96, right column text: "Constant time concatenation is possible with
  difference-lists: the idea consists in plugging the front of the second argument at the end of
  the second one. This requires two steps (figure 4) with an extra symbol, as in the case of unary
  maximum." [sic: "end of the second one" as printed; the first argument's end is meant.]
- PDF p.9 / printed p.103, "Figure 7: simple rules" (D_append-Diff redrawn with partitions).
- PDF p.12 / printed p.106, "Figure 10: difference-lists" (program text).

### Agents (figure 10, verbatim)
```
type   list, d_list
symbol Diff : d_list+ ; {list-, list+}
       D_append : d_list- ; d_list-, d_list+
       Open : d_list- ; list-, list+
```
UNSURE (typographic only): figure 10 prints `d_list` and `D_append` in a font where the
underscore is raised or partly lost ("dJist", "Dappend" in the OCR). Figure 4 clearly prints
`D_append`.
This system also uses Cons, P, O, L from system 1.

| Agent    | aux arity | principal | aux ports (declaration order; names from fig 4) | partition |
|----------|-----------|-----------|-------------------------------------------------|-----------|
| Diff     | 2 | d_list+ | `x` list- (front of the list), `y` list+ (hole at the end) | one class {x, y} (fig 6) |
| D_append | 2 | d_list- | `v` d_list- (2nd argument), `w` d_list+ (result) | discrete (fig 6) |
| Open     | 2 | d_list- | aux1 list-, aux2 list+ | discrete (fig 6) |

Drawn positions: Diff has the principal port on top, `x` below and `y` on the right going up.
D_append has `w` on top, its principal port lower left and `v` lower right. Open (fig 4, right
box) has aux2 on top (labelled `x'`), aux1 lower right (labelled `y'`) and its principal port lower
left. The declaration order of Open (aux1 = the drawn lower-right port, aux2 = the drawn top
port) is fixed by matching both figure 4 rules against figure 10. It is the reverse of
top-then-right reading order, so take care.

### Rules
R4.1, D_append-Diff (fig 4, left box; fig 7, bottom):
```
rule Diff (x y) >< D_append (v w)
  => w = Diff (x t); v = Open (t y)
```
Paper: `Diff [x, y]  )(  D_append [Open(t, y), Diff(x, t)]`.
Drawing: `w` is joined to a new Diff (arrow up) with `x` below. The new Diff's right port curves
to Open's lower-right port (the internal wire `t`). Open's top port is `y`, and its principal port
(arrow down) goes to `v`.

R4.2, Open-Diff (fig 4, right box; Open's ports named `x'` (top) and `y'` (right)):
```
rule Diff (x y) >< Open (y' x')
  => x' = x; y' = y
```
Paper: `Diff [x, y]  )(  Open [y, x]`. Drawing, right side: two wires, `x'`-`x` and `y`-`y'`.

### Example net
E2, POP ++ L (fig 4, the reduction sequence below the boxes). Free port: the line above
D_append, unnamed in the figure; I call it `r`.
```
D_append (d r) = Diff (a b)
a  = Cons (p1 a1); p1 = P ()
a1 = Cons (o a2);  o  = O ()
a2 = Cons (p2 b);  p2 = P ()
d  = Diff (c e)
c  = Cons (l e);   l  = L ()
```
That is, the first argument is the difference-list P,O,P (the last Cons's tail loops back to
Diff's `y` port), and the second is L (its tail loops back to its Diff's `y`).
Step 1 (R4.1), the middle picture:
```
r  = Diff (a t)
a  = Cons (p1 a1); p1 = P (); a1 = Cons (o a2); o = O (); a2 = Cons (p2 b); p2 = P ()
Open (t b) = Diff (c e)
c  = Cons (l e); l = L ()
```
The picture shows the top Diff's right port curving to Open, the tail of the
P-O-P list curving up to Open's other port, and Open's principal port facing the second Diff.
Step 2 (R4.2), the bottom picture:
```
r  = Diff (a e)
a  = Cons (p1 a1); p1 = P (); a1 = Cons (o a2); o = O ()
a2 = Cons (p2 a3); p2 = P (); a3 = Cons (l e); l = L ()
```
The result is the difference-list P,O,P,L, whose last tail loops back to Diff's `y` port.
Paper: "This requires two steps (figure 4)". Checkable: exactly 2 interactions, independent of
the lengths of both lists ("Constant time concatenation").

---

## System 5: polish parsing (+, 1, Plus, One, Parse)

### Where
- PDF p.7 / printed p.101, "Figure 5: polish parsing" (2 boxed rules + a 4-net reduction
  sequence).
- PDF p.6 / printed p.100, top of the left column: the grammar
  `expression : + expression expression | 1`, and "The parser takes an infinite stream of symbols
  as input, and returns a tree as well as a new stream (the rest) as outputs (figure 5)."
- PDF p.9 / printed p.103, "Figure 7: simple rules" (Parse-+ redrawn with partitions).
- PDF p.12 / printed p.106, "Figure 11: parsing" (program text).

### Agents (figure 11, verbatim)
```
type   stream, tree
symbol + : stream+ ; stream-
       1 : stream+ ; stream-
       Plus : tree+ ; tree-, tree-
       One : tree+
       Parse : stream- ; {tree+, stream+}
```
| Agent | aux arity | principal | aux ports (declaration order; names from fig 5) | partition |
|-------|-----------|-----------|--------------------------------------------------|-----------|
| +     | 1 | stream+ | `x` stream- (rest of the stream) | discrete (fig 6) |
| 1     | 1 | stream+ | `x` stream- (rest of the stream) | discrete (fig 6) |
| Plus  | 2 | tree+   | left subtree tree-, right subtree tree- | discrete (fig 6) |
| One   | 0 | tree+   | - | - |
| Parse | 2 | stream- | `u` tree+ (parsed tree), `y` stream+ (rest) | one class {u, y} (fig 6) |

Drawn positions: Parse has its principal port at the bottom (arrow down) and `u` top left, `y`
top right, which agrees with the declaration. Plus has its principal port on top and its subtrees
below, left then right.

### Rules
R5.1, Parse-+ (fig 5, left box; fig 7, right):
```
rule + (x) >< Parse (u y)
  => u = Plus (v w); x = Parse (v s); s = Parse (w y)
```
Paper: `+ [Parse(v, Parse(w, y))]  )(  Parse [Plus(v, w), y]`.
Drawing: `u` is joined to Plus (arrow up). Plus's left port goes down to the lower Parse's left
port, and Plus's right port to the upper Parse's left port. The upper Parse's right port is `y`,
and its principal port points into the lower Parse's right port. The lower Parse's principal port
goes to `x`.

R5.2, Parse-1 (fig 5, right box):
```
rule 1 (x) >< Parse (u y)
  => u = One (); y = x
```
Paper: `1 [x]  )(  Parse [One, x]`.

### Example net
E3, parsing the stream `+ 1 1 x` (fig 5, bottom row). Free ports: `u`, `y`, `x` (named in the
figure).
```
Parse (u y) = + (s1); s1 = 1 (s2); s2 = 1 (x)
```
Step 1 (R5.1), second picture:
```
u = Plus (v w)
Parse (v s) = 1 (s2); s2 = 1 (x)
s = Parse (w y)
```
Step 2 (R5.2), third picture:
```
u = Plus (v w); v = One ()
Parse (w y) = 1 (x)
```
Step 3 (R5.2), fourth picture:
```
u = Plus (v w); v = One (); w = One ()
y = x
```
Result: the tree `Plus (One, One)` on `u`, with the rest of the stream passed through (`y = x`).
Checkable: 3 interactions. Each intermediate net equals the figure's picture. In the second net,
only the lower Parse is active, because the upper one waits on the lower one's `y` port
(sequential consumption of the stream).

---

## Vicious circles and deadlock (section 2)

### E4: Append on a self-looped result creates a vicious circle
PDF p.8 / printed p.102, left column, untitled: "The trouble with vicious circles is that they
can appear unexpectedly during a computation:". The net uses system 1. Append's result port
(top) is looped by a curve back to its own `v` port (lower right). Closed net, no free ports.
```
Append (k k) = Cons (p1 a1); p1 = P ()
a1 = Cons (o a2); o = O ()
a2 = Cons (p2 a3); p2 = P ()
a3 = Nil ()
```
The paper shows `-> ... ->` (number of steps not printed), then the result:
```
k  = Cons (p1 t1); p1 = P ()
t1 = Cons (o t2);  o  = O ()
t2 = Cons (p2 k);  p2 = P ()
```
That is three Cons cells (P, O, P) whose last tail is joined to the first Cons's principal port: a
cycle of principal-to-auxiliary connections. It has no active pair and stays forever (Proposition 3).
Checkable (my derivation, not printed): 4 interactions (3 x R1.1, then R1.2). The start net is
well typed, so typing alone does not prevent deadlock. It is not simple, since Append's two
auxiliary ports lie in different partition classes yet are joined.

### E5: the degenerate case
PDF p.8 / printed p.102, left column: "By the way, we should also consider the degenerated case:".
```
Append (k k) = Nil ()
```
Reduces in 1 step (R1.2, `w = v` with `v` and `w` already joined) to a closed loop of bare wire
with no agents, drawn as an empty circle.
Checkable: the result has zero agents but is not the empty net. An implementation must decide how
to represent a wire cycle that touches no agent.

### E6: generic vicious circle (Proposition 2, case ii)
PDF p.6 / printed p.100, right column, under "ii) N contains a vicious circle:". Eight unlabelled
agents (circles) in a ring. Each agent's principal port (arrow) points into an auxiliary port of
the next agent, all in the same rotational direction. Each agent also has one or two further
dangling auxiliary ports. It is schematic: no symbols, no rules. UNSURE: the dangling port count
per agent varies (1-2) and is not meant to be significant.

---

## Linear logic correspondence (Appendix, not an interaction system)

PDF p.13 / printed p.107, "Appendix: Linear Logic". `|- A1, ..., An` means there is a *simple* net
with free variables x1..xn of types A1..An. Rules, transcribed as printed (premises / conclusion):

- EXCHANGE: `|- Γ, A, B, Δ  /  |- Γ, B, A, Δ`
- LINK: `/  |- A, A^op` (no premise)
- CUT: `|- A, Γ    |- A^op, Δ  /  |- Γ, Δ`
- Cons: `|- atom+, Γ    |- list+, Δ  /  |- list+, Γ, Δ`
- Nil: `/  |- list+`
- Append: `|- list+, Γ    |- list-, Δ  /  |- list-, Γ, Δ`
- Dupl: `|- nat-, nat-, Γ  /  |- nat-, Γ`
- Erase: `|- Γ  /  |- nat-, Γ`
- Interaction as cut elimination: CUT of `Nil` (|- list+) against `Append` (premises |- list+, Γ
  and |- list-, Δ) reduces to a CUT of |- list+, Γ against |- list-, Δ, giving |- Γ, Δ. "The concrete
  syntax Nil )( Append [v, v] is of course more concise!"
- With polymorphic typing: Times `|- A, Γ    |- B, Δ  /  |- A ⊗ B, Γ, Δ` is integrated, "but not"
  With `|- A, Γ    |- B, Γ  /  |- A & B, Γ`.

UNSURE: the premises for Cons and Dupl are printed with the dual of the declared auxiliary port
polarity (Cons aux `atom-, list-` vs premises `atom+`, `list+`; Dupl aux `nat+, nat+` vs premise
`nat-, nat-`), while the conclusion carries the principal port's own polarity. I transcribe as
printed, without normalising.

Also mentioned without rules: "Turing machines or SK-reduction, for example, can be easily
simulated within interaction nets" (p.100). **No encoding is given.** No combinator system, lambda
calculus or Turing machine rules appear in the paper.

---

## Other figures that hold no new system or net

- PDF p.2 / printed p.96: the schematic for condition 2, two generic agents joined principal to
  principal. The Proposition 1 diamond N -> P, Q -> R is abstract.
- PDF p.8 / printed p.102: partition pictures for Cons (discrete), Nil, Dupl (one class),
  Erase (one empty class). Schematics for LINK, CUT, GRAFT (Cons, Nil, Dupl, Erase), EMPTY, MIX.
- PDF p.9 / printed p.103, "Figure 6: suitable partitions": partitions for P, O, L, Append, 0, S,
  Add, Mult, Max, Aux, Diff, D_append, Open, +, 1, Plus, One, Parse (summarised in the tables
  above). Diff and Parse each have one two-port class; all the others are discrete. Figure 6 omits
  Cons, Nil, Dupl, Erase (they are on p.102) and Turn, Stile (no partition is ever given).
- PDF p.9 / printed p.103, "Figure 7: simple rules": R2.5 (Dupl-0), R2.7 (Erase-0), R5.1
  (Parse-+) and R4.1 (D_append-Diff), redrawn with partition boxes to show that their right-hand
  sides are simple. No new rules.
- PDF p.10 / printed p.104: R1.1 redrawn as "two trees with links between leafs" (names `v`, `t`,
  `x`). No new rule.

---

## Properties the text states that a benchmark could check

Conditions on rules (section 1-2; checkable syntactically on every rule above):
1. linearity: "Inside a rule, each variable occurs exactly twice, once in the left member and
   once in the right one." (p.95)
2. binary interaction: interaction only through principal ports (p.96).
3. no ambiguity: "at most one rule for each pair of distinct symbols S, T, and no rule for S, S."
   (p.96)
4. optimisation: "Right members of rules contain no alive pair." (p.96)
5. typing: "Rules are well typed." (p.100)
6. completeness: "There is a rule for each pair of matching symbols." (p.100). Checkable per
   system: every positive-principal / negative-principal pair of the same type has a rule. (My check: systems
   1, 2, 4 and 5 are complete for the declared symbols; P, O, L are atoms with no destructor.)
7. simplicity: "Rules are simple." (p.103), with the claim "With a suitable choice of partitions
   for symbols (figure 6) all rules in this paper are actually simple" (p.102), and footnote 1:
   semi-simple rules could be allowed, "but the author has no interesting example".

Propositions:
- Prop. 1 (strong confluence): if N reduces in one step to P and Q with P ≠ Q, then P and Q
  reduce in one step to a common R (from conditions 1-3). (p.96)
- Prop. 2 (stopping cases): a well-typed, finite, nonempty, irreducible N with free variables
  x1..xn has some xi connected to a principal port or another variable, or contains a vicious
  circle. (p.100)
- Prop. 3 (deadlock): "A vicious circle stays forever." (p.100)
- Prop. 4 (topological interpretation): with discrete partitions, a net is simple iff it is a
  connected graph without cycle, and semi-simple iff it has no cycle. (p.102)
- Prop. 5 (static correctness): a semi-simple (so a simple) net contains no vicious circle; the
  converse is false. (p.102)
- Prop. 6 (invariance): simple nets are closed under reduction by simple rules. (p.103)
- Prop. 7 (dynamic correctness): "A simple net will never deadlock." (p.103)

Cost and termination claims:
- Turnstile: termination is not ensured even under conditions 1-4; E1 is an infinite computation.
- "Concatenation of lists is performed in linear time with respect to its first argument." (p.96)
  Derived count: Append on an n-element first list takes n+1 interactions (n x R1.1, 1 x R1.2).
- Difference-list concatenation: "Constant time", "two steps" (p.96, fig 4).
- Polish parsing of `+ 1 1`: 3 steps (counted from fig 5, not stated in the text).
- Unary maximum must choose which argument to examine first ("local sequentiality"); "parallel or"
  is not expressible (p.96).
- "Because of the linearity, there is no need for a garbage collector" (p.104), and alive pairs can
  be kept in a stack.
- Multiplicative linear logic: "everything reduces in linear time"; "our type system does not
  ensure termination" (p.108).
- "Forbidding cycles is unthinkable, because our examples (figures 8, 4 and 11) would collapse"
  (p.102): the nets of these systems legitimately contain cycles (e.g. the Diff loops in E2).

---

## Items in paper order

| # | PDF p. | Printed p. | Item | Kind |
|---|--------|-----------|------|------|
| 1 | 1 | 95 | Append-Cons, Append-Nil (unarrowed); Cons/Nil/Append port pictures | System 1 rules R1.1, R1.2 |
| 2 | 2 | 96 | Append rules with principal ports | System 1 (same rules) |
| 3 | 2 | 96 | "unary maximum cannot be expressed as follows" | rejected rules N1-N3 |
| 4 | 3 | 97 | Figure 1: explicit duplication and erasing for unary multiplication | System 2 rules R2.1-R2.8 |
| 5 | 4 | 98 | Figure 2: extra symbol for unary maximum | System 2 rules R2.9-R2.12 |
| 6 | 4 | 98 | Figure 3: infinite computation with turnstile | System 3 rule R3.1; example E1 |
| 7 | 5 | 99 | Figure 4: concatenation of difference-lists | System 4 rules R4.1, R4.2; example E2 |
| 8 | 6 | 100 | Grammar of polish expressions; typed Cons/Nil/Append; vicious circle schematic | E6 |
| 9 | 7 | 101 | Figure 5: polish parsing | System 5 rules R5.1, R5.2; example E3 |
| 10 | 8 | 102 | Vicious circle from Append; degenerate case; partitions; LINK/CUT/GRAFT/EMPTY/MIX | E4, E5 |
| 11 | 9 | 103 | Figure 6: suitable partitions; Figure 7: simple rules | partitions; no new rules |
| 12 | 10 | 104 | Section 3 syntax; Append-Cons as two trees; `Cons [x, Append(v,t)] )( Append [v, Cons(x,t)]` | System 1 (same rule) |
| 13 | 11 | 105 | Figure 8: unary arithmetics | System 2 program text (12 rules) |
| 14 | 12 | 106 | Figure 9: lists; Figure 10: difference-lists; Figure 11: parsing | Systems 1, 4, 5 program text |
| 15 | 13 | 107 | Appendix: Linear Logic | sequent rules (not an interaction system) |

**Counts.** 5 interaction systems: (1) lists/Append, (2) unary arithmetic, (3) turnstile,
(4) difference-lists, (5) polish parsing. 19 distinct rules: 2 + 12 + 1 + 2 + 2. There are also 3
rejected non-rules (N1-N3) and the appendix's sequent-calculus correspondence. 6 example nets:
E1 turnstile, E2 POP ++ L, E3 parse `+ 1 1`, E4 Append vicious circle, E5 degenerate Append-Nil
loop, E6 the schematic vicious circle (unlabelled). Only E1-E5 are concrete and runnable.
