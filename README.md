# Frontier Express

[Play from New Orleans](https://vzhenylenko.github.io/play-frontier-train/) · [Read the Travel Guide](https://vzhenylenko.github.io/play-frontier-train/#/guide/basics) · [Choose a station](https://vzhenylenko.github.io/play-frontier-train/#/map/01)

A railway puzzle game for programmers learning [Rattle](https://github.com/anthropics/rattle). Ride from New Orleans through Denver to San Francisco, repairing contracts, tracking ownership and finding counterexamples along the way.

**Already comfortable with code?** Try [Alexandria](https://vzhenylenko.github.io/play-frontier-train/#/signal/03). The implementation of `max` is correct, but its contract accepts 9 as the maximum of 3 and 8. Choose **Solve in Rattle** and write a Boolean expression that rules out every inflated result. The practice checker tests a sample of claims and shows a counterexample when it finds one.

## Travel Guide

- [Build paths](https://vzhenylenko.github.io/play-frontier-train/#/guide/basics) lets you inspect how Rattle, Rust, Python and TypeScript reach execution. Select a stage, then use the arrow keys to follow the next step.
- [Rattle core](https://vzhenylenko.github.io/play-frontier-train/#/guide/basics/core) shows how a safe guard can turn away a train, when a borrow conflicts with a write and how a loop handles an empty car.
- [Freight challenge](https://vzhenylenko.github.io/play-frontier-train/#/guide/basics/challenge) asks you to write a loading rule. Try six examples, then test all 65,536 combinations of train length and cargo.

The 20 station guides include 62 worked examples. Change the input to see the diagram and the resulting values update together.

## First in Line

Nell was first in line. Her cornet made the Night Express. She didn’t. Find out what happened before the band plays again in San Francisco.

Try a puzzle by hand or solve the Rattle lesson at each station to collect a clue. Open the **Casebook** to pin a theory or switch to the nine-stop express. Watch the river give way to the prairie, moonlit mountains, desert and bay. At the last stop, listen to two different versions of the same six ticket requests.

## Try a lesson

- In [New Orleans](https://vzhenylenko.github.io/play-frontier-train/#/signal/01), type `!(n > 0)` and press Enter. Solve the follow-up question to earn a practice star.
- At [Dallas](https://vzhenylenko.github.io/play-frontier-train/#/guide/06), compare 254 with 255 cars. Choose **Play this lesson** and try `n < 255` to run a prebuilt Rattle program and test all 256 counts.
- In [San Francisco](https://vzhenylenko.github.io/play-frontier-train/#/guide/20), follow six ticket requests. Why does the last valid ticket get diverted?

Every station has a **See data flow** link. Select an input to trace the logic, then return to your draft. Open Python, Rust or TypeScript beside the puzzle. **Run Rust** runs the fixed WebAssembly reference on a selected example.

## What the game checks

Fifteen stations accept original expressions in a [limited practice language](https://vzhenylenko.github.io/play-frontier-train/#/guide/game). Stations 11, 12, 15, 17 and 18 use listed repairs for ownership, borrowing, proof and loop exercises. Practice stars stay separate from verified Rattle clearance.

Dallas has four reviewed Rattle builds. The compiler rejects `n < 256` for overflow. The other three have runnable programs. Try `n < 254` to see why a safe condition can still block the wrong train. Both `n < 255` and `n <= 254` pass **Test all 256**. Answer the follow-up question to clear the station.

The browser runs those prebuilt programs and cannot compile arbitrary Rattle code. Drafts, practice stars, clearance and your casebook stay in your browser. Solving a puzzle by hand only records a clue.

## Check the release

The compiler ran under QEMU. To compare each accepted program with the recorded output and the expected result for every byte, run `python3 -I checks/dallas.py` on native x86-64 Linux. The check only runs the three reviewed binaries with pinned SHA-256 hashes.

To play offline, download [the standalone game](docs/index.html) and open it in Chrome.

## License

The [MIT License](docs/Frontier-Express-LICENSE.txt) covers only original Frontier Express program code. Artwork, music, branding, narrative, lesson text and documentation are excluded. [Third-party materials](docs/notices.txt) retain their own terms.
