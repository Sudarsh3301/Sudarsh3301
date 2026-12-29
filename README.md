<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/readme/hero-dark.svg">
    <img src="./assets/readme/hero-light.svg" width="100%" alt="Sudarsh Chaturvedi, AI engineer. Three projects drawn from their own data: Unsaid finds which change broke an AI product after an update; Voice Patches turns one voice model into many specialists, 4 KB each; One Neuron ranks a persona neuron 1st of 344,064 in Qwen3-8B.">
  </picture>
</p>

I work on making frontier models reliable on real tasks. On my own time I go inside models to see what limits them, mostly on a 6 GB laptop GPU. Write-ups live on [gedanken.tech](https://gedanken.tech).

### Agents on real tasks

**[unsaid](https://github.com/Sudarsh3301/unsaid)**: a 24/7 QA team for AI products. When an AI product fails, it still sounds smart, so nobody reports it. After every update, Unsaid shows which answers changed and which change did it. 92 of 100 alarms are real failures, and it checks 50,000 runs in 5 seconds on one CPU core, with no API bill. Tested on 27,000 runs from 5 AI products. [Try it in your browser](https://sudarsh3301.github.io/unsaid/try.html) · [2 minute film](https://youtu.be/ypNN5XkfUvg)

The work that led to it:

- **[trace-analysis](https://github.com/Sudarsh3301/trace-analysis)**: on 7,760 agent runs from 20 models, knowing the task predicted failures better than reading the traces.
- **[agent-failure-tagger](https://github.com/Sudarsh3301/agent-failure-tagger)**: a fine-tuned 0.8B model that points at the first bad step. On coding agents its first guess is exact 45% of the time, against 12% for zero-shot Jev.
- **[forkfault](https://github.com/Sudarsh3301/forkfault)**: replays a failed run with one step fixed, to prove which step broke. Its first pick is right in 76% of 445 failed runs.

### Inside models

**[voice-patches](https://github.com/Sudarsh3301/voice-patches)**: one open voice model becomes many specialists by writing 2,048 numbers into its weights, 4 KB each. Whispering works in 27 of 40 sentences, against 4 of 40 with a prompt. Four voices run at once, faster than real time, on a 6 GB GPU. [Hear all seven](https://cdn.jsdelivr.net/gh/Sudarsh3301/voice-patches@main/demo/specialists.mp4) · [Article](https://gedanken.tech/blog/voice-built-by-hand/)

**[one-neuron-is-all-you-need](https://github.com/Sudarsh3301/one-neuron-is-all-you-need)**: a method that finds persona neurons in Qwen3-8B. It ranks the published "Yellow Emperor" neuron 1st of 344,064 (a plain difference of means puts it 30th) and found a new neuron that makes the model speak as Napoleon. [Explorer](https://sudarsh3301.github.io/one-neuron-is-all-you-need/explorer.html)

**[ghost-in-weights](https://github.com/Sudarsh3301/ghost-in-weights)**: a backdoor planted in 3 of 12,288 neurons of an 8B model's last MLP, and the defense the paper did not test. Pruning the 7 quietest neurons takes it from 75% to 0%. [Demo](https://sudarsh3301.github.io/ghost-in-weights/explorer.html)

### Legal AI

**[contract-twin](https://github.com/Sudarsh3301/contract-twin)**: run a deal, such as a share sale or an IPO, against a whole contract portfolio and see which contracts need consent or notice, with the clause quoted. An open model reads each contract once, and fixed rules decide. [Live demo](https://contract-twin.vercel.app)

**[killing-cases](https://github.com/Sudarsh3301/killing-cases)**: AI agents attack a legal brief using only the docket as filed. On one real US case they found 6 of the 7 reasons the court later gave, 77 days before the ruling. [Live demo](https://killing-cases.vercel.app)

### Also

- GPU kernels for an 8x H200 node, written on a laptop RTX 3050: #102 of 1,410 teams, MUSE Open Kernel Challenge (Oct 2026).
- 6 merged PRs to [WarpBoot](https://github.com/BeastBoyyy/warpboot/pulls?q=is%3Apr+author%3ASudarsh3301+is%3Amerged), a Linux computer that runs on the GPU in a browser tab: agents can run commands in, snapshot and fork the machines.
- 4 merged PRs to open maths research: checks and conditional improvements on [integer multiplication bounds](https://github.com/CrocSwap/integer-mult-bounds/pulls?q=is%3Apr+author%3ASudarsh3301+is%3Amerged) and the [quasi-Riemann Hypothesis](https://github.com/rohanarun/quasi-rh-hillclimb/pull/2).

### Recently shipped

<!-- recent starts -->
- 2026-12-28: [unsaid](https://github.com/Sudarsh3301/unsaid), The 24/7 QA department for companies that ship AI products: what broke after an update, and which change did it.
- 2026-12-26: [voice-patches](https://github.com/Sudarsh3301/voice-patches), Weight-space programming: carving specialists out of one millionth of a voice model. New moods and new people for Qwen3-TTS, 4 KB each.
- 2026-12-23: [forkfault](https://github.com/Sudarsh3301/forkfault), Counterfactual replay QA for AI agents: fork a failed run, flag the broken step, prove the fix by replay.
<!-- recent ends -->

Day job: Associate Developer (Forward Deployed Engineer role) at SVAM International, putting AI systems into clients' products.

[gedanken.tech](https://gedanken.tech) (portfolio and writing), [LinkedIn](https://www.linkedin.com/in/sudarsh-chaturvedi), chaturvedi.sudarsh@gmail.com
