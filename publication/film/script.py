"""The spoken script. A vertical bar is a caption boundary within the same take."""

CHAPTERS = [
    (
        "Two different questions",
        [
            "Two workers are checking the same claim.|One has finished. Its proof has already been checked.|The other worker is still running.",
            "Can the supervisor publish a verdict?|Under the rules of this study, no.|Suppose the second worker crashes. Still no.",
            "Now imagine you're wiring up the light|that tells a user we're waiting for a worker.|Before the crash, that light should be on.|Afterwards, it should be off.",
            "Calling both states blocked answers one question|and loses the answer to the other.|What would a Lean proof of that loss look like?",
        ],
    ),
    (
        "Start a Lean study",
        [
            "In Codex, call Theory Builder|and set the target to Lean.|Give it a question in plain language.|What does the supervisor need to remember|to decide whether to publish?",
            "First, the coordinator makes the rule precise.|Every worker must provide a checked proof|or confirm a clean cancellation.|At least one proof is required.",
            "Theory Questions looks for other decisions|a user might need to make.|A separate investigator tries to break the rule|on concrete examples.|Both start from the raw reports.",
            "Freeze the original rule.|Keep some application tasks out of the builders' hands.|Later, a fresh user will try them|with just the published interface.",
        ],
    ),
    (
        "How small can a summary be?",
        [
            "The standard study has four independent builders.|One keeps all five worker statuses as a baseline.|The others use Theory Birds|to try different ways of describing the problem.",
            "One builder compares workers by experiment.|Another designs a way to merge whole groups.|A third offers to remember|where the first proof came from.",
            "For the publication decision,|all three arrive at the same grouping.|A proof helps. Cancellation is neutral.|A running worker, a crash, or a refutation|will keep the group from publishing.",
            "Could we compress those three classes into two?|Let's run a pair of experiments.|On its own, only a proof can succeed.",
            "Now give each worker a peer with a proof.|A cancellation lets the group publish.|A blocker still stops it.|Read down the columns.|Every class has a different pattern.",
            "The Lean theorem goes further.|Workers in the same class agree|with every possible finite group of peers.|Different classes can always be told apart.",
        ],
    ),
    (
        "Hand it to a new user",
        [
            "Now freeze the four interfaces.|Each new user gets compiled Lean definitions,|a list of theorems, and a task.|The authors' private notes stay behind.",
            "Following Theory Frogs, the client tries|the interface without hints.|Replace a cancelled worker with a proof.|When does that turn a refusal into permission?",
            "If another worker blocks, you're still stuck.|If a peer already had a proof and nobody blocked,|you could already publish.|That leaves just one possibility.|Every other worker was cancelled.",
            "All four clients proved that result in Lean.|One client even proved a lemma|that was already available.|It was missing from the list we gave them.|We fixed the handoff instructions.",
        ],
    ),
    (
        "Prove what was lost",
        [
            "Save that first attempt.|Now ask the user to recover the waiting light.|A running worker and a crashed worker|both have the very same code.",
            "Imagine a function that reads this code|and sets the light correctly.|With no other workers,|it would have to return both true and false|on the very same input.",
            "Here is the entire Lean proof.|Assume the summary is adequate.|Apply that assumption to running and crashed.|Their codes agree. The list of peers is empty.|The two answers contradict each other.",
            "Split blocked into waiting and veto.|A crash and a refutation can still share a code.|That would change if a user needed to know|why the check failed.",
            "Erase the new distinction|and we get the old decision back.|A fifth user proved that the combined interface|can merge whole groups of workers|and still answer both questions.",
        ],
    ),
    (
        "When a message arrives twice",
        [
            "The original brief supplied the waiting example.|Two investigators, one using the question skill|and one simply brainstorming,|raised another issue.|What if the supervisor can never read|the worker records again?",
            "Keep one permanent proof.|Three other workers must acknowledge cancellation.|If each message arrives exactly once,|a counter is enough.|We publish when it reaches zero.",
            "Now allow retries.|In the top history, Alice has answered.|In the bottom one, Ben has answered.|Either way, two people are left.",
            "Deliver Alice's message to both histories.|On top, it's a repeat. Below, it's new.|Now Cora answers both.|The top group is waiting for Ben.|The bottom group can publish.",
            "With retries, every possible set of missing workers|can be distinguished by future messages.|For ten workers the minimum jumps|from eleven possible memory states|to one thousand and twenty four.",
        ],
    ),
    (
        "Check the assumptions",
        [
            "Run make verify in the evaluation package.|It rebuilds the Lean proofs, prints their types,|and checks which axioms they use.",
            "The Lean kernel can check what follows|from an assumption about delivery.|Someone still has to establish|that the real transport keeps that promise.",
        ],
    ),
    (
        "The next experiment",
        [
            "Keep the first theorem with its original assumptions.|Save the example that forced the revision.|When you resume the study,|one evolution adds another round of alternatives|and fresh tests.",
            "Try one more change.|Any worker can leave the group.|Which groups would still be allowed to publish|if one worker left?",
            "One proof and a cancellation used to look|just as good as two proofs.|Take away the first proof.|Now only the second group can publish.",
            "A question like that gives Theory Builder|a place to start.|Give it two cases your current summary treats alike,|and ask which future decision tells them apart.",
        ],
    ),
]

# Pronunciation changes only. Captions and the transcript retain the original text.
SPOKEN = {}


def beats():
    for index, (title, items) in enumerate(CHAPTERS, 1):
        for j, caption in enumerate(items):
            yield f"{index:02}{chr(97 + j)}", caption


if __name__ == "__main__":
    print(len(CHAPTERS), "chapters", len(list(beats())), "beats")
    print(sum(len(s.replace("|", " ").split()) for _, s in beats()), "words")
