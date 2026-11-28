"""Nets as text: equations between ports, as on the right-hand side of a rule.

    Add (z one) = S (S (0)) ; one = S (0)

``Add (z one)`` is a node and stands for its principal port; its auxiliary ports are given
in brackets, left to right. A name that is not an agent is a wire if it occurs twice and a
free port if it occurs once. An agent with a parameter takes it after its name: ``atom 3``.
Equations are separated by ``;`` or new lines. ``y = x``, with each name occurring
nowhere else, is two free ports joined to each other.

``build`` is the inets kernel's reader (inets/kernel/src/inets_kernel/session.py), copied
here until it moves into the inets library. ``show`` writes a net back in the same form,
so a result can be compared with an expected one as text.
"""

import inets
from inets.net import _FREE
from inets.system import tokens


class NetTextError(Exception):
    pass


def build(system, text):
    """A net from equations: ``(net, {free port's name: port})``."""
    net = inets.Net(system, inets.Library())
    agents = system.agents
    seen, count, straight = {}, {}, []

    def meet(name, port):
        count[name] = count.get(name, 0) + 1
        if count[name] > 2:
            raise NetTextError(f"the wire {name} has more than two ends")
        if name in seen:
            net.wire(seen.pop(name), port)
        else:
            seen[name] = port

    def term(toks):
        if not toks:
            raise NetTextError("an equation is PORT = PORT, and one side is missing")
        head = toks.pop(0)
        if head in ("(", ")", "=", ";"):
            raise NetTextError(f"expected a node or a wire, not {head}")
        if head not in agents:
            return head
        agent = agents[head]
        param = None
        if agent.param:
            if not toks:
                raise NetTextError(f"{head} takes a parameter")
            word = toks.pop(0)
            param = int(word) if word.isdigit() else word
        n = net.add_node(head, param)
        if agent.arity:
            if not toks or toks.pop(0) != "(":
                raise NetTextError(f"{head} needs its {agent.arity} ports in brackets")
            i = 0
            while toks and toks[0] != ")":
                i += 1
                if i > agent.arity:
                    raise NetTextError(f"{head} has {agent.arity} auxiliary ports")
                kid = term(toks)
                if isinstance(kid, str):
                    meet(kid, inets.Port(n, i))
                else:
                    net.wire(inets.Port(n, i), kid)
            if not toks or i != agent.arity:
                raise NetTextError(f"{head} has {agent.arity} auxiliary ports")
            toks.pop(0)
        return inets.Port(n, 0)

    for equation in text.replace("\n", ";").split(";"):
        if not equation.strip():
            continue
        toks = tokens(equation)
        a = term(toks)
        if not toks or toks.pop(0) != "=":
            raise NetTextError("an equation is PORT = PORT: " + equation.strip())
        b = term(toks)
        if toks:
            raise NetTextError("unexpected " + toks[0] + " in: " + equation.strip())
        if isinstance(a, str) and isinstance(b, str):
            straight.append((a, b))  # two free ports joined to each other: checked below
            continue
        if isinstance(a, str):
            meet(a, b)
        elif isinstance(b, str):
            meet(b, a)
        else:
            net.wire(a, b)
    free = {}
    for a, b in straight:
        if a == b or a in count or b in count or sum(a in x or b in x for x in straight) > 1:
            raise NetTextError(f"{a} = {b} joins two wires: write one name for both")
        free[a], free[b] = net.free(), net.free()
        net.wire(free[a], free[b])
    for name, port in seen.items():
        free[name] = net.free()
        net.wire(free[name], port)
    return net, free


def show(net, free):
    """The net as equations, read from its free ports in order of name, then from what is
    left. Trees hanging from a free port print as one term; any other joining of two ports
    is a wire named ``w1``, ``w2``, ... in the order met. An empty net is ``""``."""
    name_of = {p.node: name for name, p in free.items()}
    visited, wires, done_free = set(), {}, set()

    def node(n):
        visited.add(n)
        kind = net.kind[n]
        head = kind + (f" {net.param[n]}" if n in net.param else "")
        arity = net.system.agents[kind].arity
        if not arity:
            return head
        return head + " (" + " ".join(follow(inets.Port(n, i)) for i in range(1, arity + 1)) + ")"

    def follow(p):
        q = net.link[p]
        if net.kind[q.node] == _FREE:
            done_free.add(q.node)
            return name_of[q.node]
        if q.index == 0 and q.node not in visited:
            return node(q.node)
        key = frozenset((p, q))
        if key not in wires:
            wires[key] = f"w{len(wires) + 1}"
        return wires[key]

    lines = []
    for name in sorted(free):
        p = free[name]
        q = net.link[p]
        if p.node in done_free or (net.kind[q.node] != _FREE and q.index != 0):
            continue  # joined to an auxiliary port: it is named where that node is written
        done_free.add(p.node)
        lines.append(f"{name} = {follow(p)}")
    # What no free port reaches (rings, closed nets): agents with auxiliary ports first,
    # so that a leaf is written inside the agent that holds it.
    rest = [n for n in sorted(net.kind) if net.kind[n] != _FREE]
    for n in sorted(rest, key=lambda n: net.system.agents[net.kind[n]].arity == 0):
        if n in visited:
            continue
        left = node(n)
        lines.append(f"{left} = {follow(inets.Port(n, 0))}")
    return "; ".join(lines)


def same(a, free_a, b, free_b):
    """Whether two nets are the same up to the numbering of their nodes: a one-to-one map
    of nodes that keeps agents, parameters, free ports' names and every wire, port for
    port. Searches by backtracking from the free ports, so it is meant for small nets."""
    if set(free_a) != set(free_b):
        return False
    def nodes(net):
        return sorted(n for n, k in net.kind.items() if k != _FREE)
    def label(net, n):
        return net.kind[n], net.param.get(n)
    na, nb = nodes(a), nodes(b)
    if sorted(map(str, (label(a, n) for n in na))) != sorted(map(str, (label(b, n) for n in nb))):
        return False

    def ports(net, n):
        k = net.kind[n]
        return 1 if k == _FREE else net.system.agents[k].arity + 1

    def extend(m, start):
        """Follow wires from the pairs in ``start``; the grown map, or None on a clash."""
        m, used, todo = dict(m), set(m.values()), list(start)
        while todo:
            x, y = todo.pop()
            for i in range(ports(a, x)):
                p, q = a.link.get(inets.Port(x, i)), b.link.get(inets.Port(y, i))
                if p is None or q is None:
                    if p is not q:
                        return None
                    continue
                if p.index != q.index or label(a, p.node) != label(b, q.node):
                    return None
                if p.node in m:
                    if m[p.node] != q.node:
                        return None
                elif q.node in used:
                    return None
                else:
                    m[p.node] = q.node
                    used.add(q.node)
                    todo.append((p.node, q.node))
        return m

    def search(m):
        if m is None:
            return False
        rest = [n for n in na if n not in m]
        if not rest:
            return True
        x, used = rest[0], set(m.values())
        return any(search(extend({**m, x: y}, [(x, y)]))
                   for y in nb if y not in used and label(b, y) == label(a, x))

    start = [(free_a[k].node, free_b[k].node) for k in free_a]
    return search(extend(dict(start), start))
