# <PREFIX> — <domain name>

**Code:** `<where this domain's code lives>`

> What this domain is responsible for and what crosses its boundary. Behaviour lives in the
> specs and the list of specs lives in `_tsugite/specs/INDEX.md`; neither is repeated here.

---

## Responsibility

[Two or three sentences. What this domain is for — and what it is *not* for, where that is
easy to assume.]

## Owns

Data this domain alone owns. Other domains never reach it directly.

| What | Holds |
|---|---|
| — | — |

## Exposes

The boundary. Everything here has consumers, so changing it is breaking until proven
otherwise.

| What | Kind | Version | Spec |
|---|---|---|---|
| — | — | — | — |

## Consumes

What this domain depends on from other domains. "None" is a good sign.

| What | From | Version |
|---|---|---|
| — | — | — |

## When a spec touches two domains

It belongs to the domain that **owns the data**. The other side is a Consumes entry
pointing at the other domain's Exposes table — not a second copy of the spec.
