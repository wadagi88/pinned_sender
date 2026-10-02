# PinnedFlow — sender prototype

A clickable simulation of the unified sender app, in plain HTML. Sixty-seven screens
across nine flows. No data, no backend — every screen is real markup you can open and
read on its own.

Open `index.html` — every screen is on the board as a small mock phone, live rather
than a picture, so the board can never drift from what it shows. Its counts are derived
too: a flow is a named set of screens and the card states the size of the set, so adding
a screen updates the board instead of dating it. The board also states the two laws the
screens lean on — the four modes drawn in their own markers and colours, and what each
money colour means — rather than leaving them to be inferred from sixty-seven
thumbnails. Or serve it:

    cd ~/pinned-sender-proto && python3 -m http.server 3090

(There is a `sender-proto` entry in `pinned-app2/.claude/launch.json` on port 3090,
next to the existing `runner-proto` on 3080.)

## What this is

The **sender** half of the pair. `~/pinned-runner-proto` is the runner half, and this
folder shares its `assets/app.css` and `assets/app.js` so the two surfaces stay one
family — same tokens, same phone shell, same status bar, same keyboard shortcuts.
Everything sender-specific is appended at the bottom of `app.css` under
`Sender additions`; nothing above that line was changed. Two icons aside, `app.js` is
the runner's, minus the scenario chip (a virtual host sets a trip-fee mode on the
runner side; on the sender side that choice is made inside the send itself, `j3-01`).

## Getting around

- Every primary button is a real link, so a journey walks end to end.
- `h` highlights every tappable target · `←` goes back · `i` returns to the index.
- Filenames carry the screen ID the spec uses: `j3-04-code-held.html` is J3-04.

## Two ways in

The index offers both. **By journey** — the nine numbered sections, start to finish.
And **by intent** — twelve things a person opens the app to do (*send from a Pod, track
something coming to me, collect at a Pod, pay to release a held code, log in*), each
entering the same screens where the intent actually begins.

Worth saying out loud: **Parcels is the receiver's surface as much as the sender's.**
A signed-up receiver sees an incoming parcel under *Incoming* the moment it is booked,
matched on the phone number the sender already gave. Someone with no account keeps the
SMS and the public page, and that page's *Use app* is the loop that turns a receiver
into a sender.

## How the board is arranged

Two flows, then everything else by who is doing it. Every screen sits in exactly one
group, and the generator refuses to build a board that leaves one out or lists one twice.

**Five ways in**, on the board: a first send with no account, a signed-in send, getting
an account, a business batch, and a station's day.

1. **The send** — splash → the map → size & speed → details & pay.
2. **Account** — from the map's Account tab: sign in, sign up, and the way up to a
   business account.
3. **Sending options** · 4. **Receiving options** · 5. **Business and station**

**Parcels is one surface with three tabs** — All, Incoming, Sent — and all three are real
screens. They were tab-shaped buttons that went nowhere. Rows carry what is *happening*
to a parcel, not just what it is: a rider closing in with a distance and an ETA, or how
much free storage is left.

**There is no route step.** The route is settled on the map, where both ends already
live, so a screen that showed the same pair again was a tap for nothing. Details & pay
has two modes: signed in it asks only for the receiver; signed out it takes a number and
a code alongside the receiver.

| | | |
|---|---|---|
| J0 | Log in and create an account | 5 screens |
| J1 | First run → a finished Pod-to-Pod drop | 9 screens |
| J2 | Pickup at my door → their door | 8 |
| J3 | Pod → door, with the code held | 8 |
| J4 | Collecting at a Pod — signed up, and not | 8 |
| J5 | Business sender · a batch | 8 |
| J6 | Parcel handler · station, trip, settlement | 7 |
| J7 | When it goes wrong | 8 |
| J8 | Individual → Business | 5 |

## One thing that will bite you

`assets/app.css` and `assets/sender.js` are loaded with a `?v=N` query. **Bump `V` in
the generator when you change either**, or the browser serves the old stylesheet against
new markup and you debug a rule that is already correct. It cost me twenty minutes on
the To section's hidden label.

## One component per question

A phone number is asked for on three screens, a code on two, and a business describes
itself on two — signing up, and upgrading. Each of those is one component now, so the
copies cannot drift apart. The business questions in particular were two different sets
of questions for the same job; they are the same four everywhere, and only the
credentials differ, because on an upgrade there is already an account.

**First run is where the colour law is taught.** The two callouts carry the green and
the orange dot beside the network each one names, and the body states it plainly —
every border, route and marker afterwards depends on knowing it.

## Two encodings on the send pair, kept orthogonal

**Shape says which end it is** — a filled dot starts, a ring lands.
**Colour says which network carries it** — green for the locker network, a Pod at either
end; orange for the rider network, a door at either end, and it is the same orange the
runners wear on the map. A glance at the border answers *who is moving this* before a
word is read. Both ends can be green; that is the point.

## What the first screen withholds, and why

Three things wait until they mean something, and all three buy map back:

- **Bay counts** appear once a Pod is **locked in** — not when one is merely offered. The
  nearest Pod is a suggestion, so it reads "Nearest to you — tap to lock it in", and the
  bays only arrive once one is actually picked from the list.
- **We only suggest what we could know.** Pods near *you* can be listed on sight, because
  the phone has a fix. Where the receiver lives cannot be, so the destination — Pod or
  door — stays a bare field and only answers once you start typing.
- **The To section carries no copy.** It is labelled and what goes in it is picked, so
  a placeholder would only be the label said twice. Editing it scrolls it into view
  rather than leaving the work below the fold.
- **The action is hidden** until a send is started. A docked button and a floating tab
  bar were fighting for the same strip; nothing has been started yet, so the menu wins.
  The moment either end is touched, the action takes the strip and the menu steps aside.

The **work homes** follow the same rule with a different trigger. They have no composer,
so what starts there is a *selection*: tick parcels off the floor and the menu gives up
the strip to what you can now do to them — *Chase receivers* on the business home,
*Build a trip* on the handler's. Clear the last tick and the menu comes back, which the
send sheet never needs, because once a send is started you are in it. The row still
opens the parcel; only the box selects, so nothing was taken away to add the behaviour.

The docked **Send now** is gone from those screens: Send is already a tab, so it was the
same action twice and the two were fighting for one strip.

**Parcels** follows the same rule: tick rows and the menu gives up the strip — *Navigate
to Pod* on a receiver's Incoming, *Share tracking* on a business batch. The row still
opens the parcel; only the box selects.

Where there is nothing to select, the strip is simply the menu's, and that is the
finished state rather than a gap: `j8-05` has no list, the parcel **detail** screens are
one parcel each with their actions in the content, and **Account** is a settings list —
selecting a setting means nothing. A selection mode there would be a pattern applied for
its own sake.

Selection is **one mechanism**, not one per screen. The handler's trip builder had its
own checkboxes that looked alike and behaved differently — it uses the shared rows now,
and its action appears on selection instead of sitting in a footer whether or not
anything is picked.

**Money reads the same wherever it appears**, and its colour says which kind it is
before the label is read. The trip side is always gold — the fee, storage, a return leg,
anything the network charges. Goods owed to a seller are always rose. A settled total,
whether it is being paid or coming back, is navy. That rule came out of the
receiver-modes work, where the point is that two payments never share a highlight so
nobody has to ask "KES 2,400 for what?"; the exception screens were stating money four
different ways and now state it one.

**Time and money are told apart.** Storage was being shown as a clock with a figure in
it, which reads as a deadline rather than a debt. The amount owed is a gold money block
now; the free window and what ends it stay a clock. Both appear, and neither pretends to
be the other.

**A parcel reads the same at every point of its life.** Tracking and drop-off screens
each used to state the route their own way — prose on one, a bespoke navy panel on
another, a tinted row on a third. They all use the one route component now, and its two
legs are coloured independently, so a Pod-to-door send is green above orange on the
booking screen, on the drop screen, in transit, at the held code and at delivery.

Every send screen carries the same treatment. Steps 2 and 3 restate the route in a
summary that wears the same two markers step 1 used — and that summary is the way back,
which the original board called BACK TO EDIT and was right to.

The live count sits on the map — `7 runners · 14 Pods near` — once, rather than on the
map *and* in the From section. That duplication cost the map a row it could not spare.

## Where login details come in

Two places, and they ask for different things because the two audiences are different.

- **`j0-01` Log in**, reached from the map's **Account** tab. An individual gives a phone
  number and gets a code (`j0-02`). A business, parcel handler or corporate gives Google,
  or a work email and password.
- **`j1-05` Details & pay, signed out** — signing in *inside* a send, so the send is not
  lost. Choosing **Myself** asks for a number; choosing **A business** swaps the panel for
  Google plus a work email and password. Before this, that screen only ever offered a
  phone field, so a business starting a send had nowhere to put its details.

Handlers and corporates never sign *up* — they are created by Pinned and only ever log in.

## Every control does something

A sweep of all 67 screens for controls that look pressable and are not. Everything now
either acts, navigates, or says plainly that it is out of scope for a backend-less
prototype — *Printing is not in this prototype*, *Branch switching is not in this
prototype* — shown as a brief note rather than a button that silently does nothing.

## What actually runs

**Step 2 is live.** Pick a size, a speed or a handling and every price on the screen
moves with it — the four speed cards always show what you would actually pay. Price is
*distance × size × service × handling*, with handling at ×1.00 / ×1.15 / ×1.40.

> **This diverges from `pinned_pricing_routing_logic_v4`**, where the formula is distance
> × size × service only. Handling as a multiplier is the user's decision and is a change
> in core, not just in the app.

A size with no bay at the origin is disabled, not annotated.

**Details & pay is live.** A recent receiver fills the two fields below it — otherwise
it is decoration. Pay-on-delivery rewrites the action to say who is paying (*Book · Lucy
pays KSh 100*), because a toggle that does not change the button is a lie about who
owes. The verified number links to sign-in so it can be changed.


`j1-02` and `j2-01` are not pictures of the send composer — the pair works. Switching
either end repaints the mode, the seam, the button's label and where it goes. Choosing
**My location** runs a locating state and lands a real editable address (the pin is
never quite the gate, so a gate number can be typed in). Choosing **At their door**
makes you pick a destination from suggestions rather than type into the void, which is
what the web autocomplete does. The bay row disappears when the origin is a door,
because a door has no bay. Stubs live at the top of `assets/sender.js`.

## What each step is for

**Step 1** settles the route. **Step 2 settles the price** — it ends on the number, in
gold, with the rule stated: locked the moment you continue, and dispatch batching or
rerouting it afterwards does not move it. **Step 3 is the payment**, and for an
individual sender everything on it leads to one M-Pesa STK button.

A business sender gets what an individual does not (`j5-09`): **who pays the trip** —
me, them before it moves, or them on delivery — and, independently, **whether goods are
owed**. Six combinations over the same screens, from the receiver-modes work. The colour
rule travels with them: the trip fee is always gold, the goods are always rose, and the
two never share a highlight, so nobody asks "KES 2,400 for what?"

## Three things to get right in the build

1. **Four modes come from two questions**, never a list: both ends answer *a Pod, or an
   address?* Send `pod_to_pod` / `pod_to_user` / `user_to_pod` / `user_to_user` with
   underscores — a hyphen silently skipped the door uplift on the web.
2. **Four codes, one hold.** Only the doorstep handover code is ever withheld
   (`code_held? == trip_fee_due? || goods_owed?`), it is generated on release rather
   than at booking, and it is never cached or derived client-side. The pickup code is
   never held — a runner must always be able to collect.
3. **Pods are static, runners move.** Two layers, two refresh models: Pods fetch once
   per area and cache (what is live on them is the bay count); runners are a live
   subscription with interpolation between fixes.

## Editing it

The HTML is **generated**. Edit `_build/*.py`, never the `.html` — a rebuild overwrites
your change. `sslib.py` holds the components and the tokens; `s0 … s6`, `s78` and
`sindex` each emit one journey group and the board.

    ./_build/build.sh

That rebuilds all 67 screens and then runs `_build/lint.py`, which is the design laws
written as checks: a route leg with no network colour, a money block with no tone, a
selectable row without the shared box, a control that looks pressable and does nothing,
a hand-written count on the board, a stale asset version. Every rule is there because
that bug shipped once. If you add a component, add its invariant.

One rule you must not forget: **bump `V` in `sslib.py` whenever you touch `app.css` or
`sender.js`.** Assets are cache-busted `?v=N`, and without the bump the browser serves
old CSS against new markup and you will trust a stale render.

## Where the contract lives

These are the screens, not the contract. Surfaces, state rules, the 21-state machine
behind the 13 app-facing labels, and the open questions are in
`~/pinned-docs/SENDER_APP_SPEC.md`. Where a screen and the spec disagree, the spec wins.
`~/pinned-docs/SENDER_APP_HANDOFF.md` is the short version for picking this up cold:
where things live, the laws, the gotchas, what is still open.

---

## Hosting it on Netlify

The repo holds the **generators**, not their output. Netlify runs `_build/build.sh` on
every push, so a change to `_build/*.py` or `assets/*` is live as soon as it lands on the
default branch. `netlify.toml` already says so.

**`build.sh` ends by running `lint.py`, which exits non-zero when a design law is
broken** — so a dead control, an unbalanced tag or a dead link **fails the deploy** rather
than shipping. That is the point of wiring it this way.

### Once, to set it up

```sh
cd ~/pinned-sender-proto
git init && git add -A && git commit -m "Sender prototype"
git branch -M main
git remote add origin git@github.com:<org>/pinned-sender-proto.git
git push -u origin main
```

Then in Netlify: **Add new site → Import an existing project → GitHub →** pick the repo.
It reads `netlify.toml`, so leave the build command and publish directory alone.

### After that

```sh
./_build/build.sh      # check it locally first — lint runs at the end
git commit -am "..."   # and push
```

The built HTML is **gitignored on purpose**: with it committed there would be two sources
of truth in the repo, and the first rule of this prototype is that the HTML is generated
and never edited by hand. A fresh clone runs `./_build/build.sh` before previewing.

### Previewing a branch

Netlify builds every branch and every pull request to its own URL, which is the cheap way
to put a redesign in front of someone without touching the main link.
