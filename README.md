<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="Sudarsh Chaturvedi, AI engineer. Three results: a published persona neuron ranked 1st of 344,064 in Qwen3-8B; a small model that finds the exact bad step in failed coding-agent runs 45% of the time against 12% for zero-shot Jev; a 3-neuron backdoor in an 8B model removed by pruning the 7 quietest neurons.">
</p>

I work on making frontier models reliable on real tasks. On my own time I go inside models to see what limits them, mostly on a 6 GB laptop GPU. Write-ups live on [gedanken.tech](https://gedanken.tech). Each project below is public and says where it stops working.

### Inside models

**[one-neuron-is-all-you-need](https://github.com/Sudarsh3301/one-neuron-is-all-you-need)**: a method that finds persona neurons in Qwen3-8B. It ranks the published "Yellow Emperor" neuron 1st of 344,064 (a plain difference of means puts it 30th) and found a new neuron that makes the model speak as Napoleon. [Explorer](https://sudarsh3301.github.io/one-neuron-is-all-you-need/explorer.html)

**[ghost-in-weights](https://github.com/Sudarsh3301/ghost-in-weights)**: a weight-edit backdoor (Lazarus, 2026) planted in 3 of 12,288 neurons of an 8B model's last MLP, and the defense the paper did not test. Pruning the 7 quietest neurons takes the backdoor from 75% to 0%. One model, one seed, 24 test prompts.

### Agents on real tasks

**[trace-analysis](https://github.com/Sudarsh3301/trace-analysis)**: 7,760 public τ-bench conversations from 20 models. How often other models failed a task predicts failure at AUROC 0.86, and trace signals add nothing on top. [Site](https://sudarsh3301.github.io/trace-analysis/)

**[agent-failure-tagger](https://github.com/Sudarsh3301/agent-failure-tagger)**: a 0.8B open model with a 20 MB fine-tune that reads a finished agent run and points at the first bad step. On coding-agent runs its first guess is exact 45% of the time, against 12% for zero-shot Jev; on tool-use runs they tie.

**[forkfault](https://github.com/Sudarsh3301/forkfault)**: restores a failed agent run at any step, changes that one step and replays it, to prove which step broke. On 445 failed τ²-bench runs it picks the broken step first try 76% of the time (last-successful-action rule: 70%). In 4 replayed runs, fixing that step passed 16 of 16 replays; resuming unchanged passed 0 of 16.

**[killing-cases](https://github.com/Sudarsh3301/killing-cases)**: AI agents attack a legal brief using only the docket as filed. On one real US case they found 6 of the 7 reasons the court later gave, 77 days before the ruling.

### Also

- GPU kernels for an 8x H200 node, written on a laptop RTX 3050: #102 of 1,410 teams, MUSE Open Kernel Challenge (Oct 2026).
- 4 merged PRs to open maths research: checks and conditional improvements on [integer multiplication bounds](https://github.com/CrocSwap/integer-mult-bounds/pulls?q=is%3Apr+author%3ASudarsh3301+is%3Amerged) and the [quasi-Riemann Hypothesis](https://github.com/rohanarun/quasi-rh-hillclimb/pull/2).

### Recently shipped

<!-- recent starts -->
- 2026-12-26: [voice-patches](https://github.com/Sudarsh3301/voice-patches), Weight-space programming: carving specialists out of one millionth of a voice model. New moods and new people for Qwen3-TTS, 4 KB each.
- 2026-12-23: [forkfault](https://github.com/Sudarsh3301/forkfault), Counterfactual replay QA for AI agents: fork a failed run, flag the broken step, prove the fix by replay.
- 2026-12-19: [agent-failure-tagger](https://github.com/Sudarsh3301/agent-failure-tagger), A 0.8B open model with a 20 MB LoRA fine-tune that finds the step where an AI agent's run went wrong.
<!-- recent ends -->

Day job: Associate Developer (Forward Deployed Engineer role) at SVAM International, building production agents for a legal AI client.

[gedanken.tech](https://gedanken.tech) (portfolio and writing), [LinkedIn](https://www.linkedin.com/in/sudarsh-chaturvedi), chaturvedi.sudarsh@gmail.com
