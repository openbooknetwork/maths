"""The reviews of the workflows. Winslow's Producer and Reviewer mixins set the statuses of a review task from its
reviewer's files, and each producer gives the fingerprint of its work. This module builds the context a reviewer's
agent writes a round with, and reads whether a reviewer has passed the work as it stands. Each reviewer has its
own folder: REVIEWS_DIR, then the identity of the workflow, then the identity key of the reviewer.
"""

import json

from winslow import Producer
from winslow.exceptions import ReviewCycleError
from winslow.review import ReviewState


def reviewed(reviewer):
    """The producers the reviewer reviews."""
    return [task for task in reviewer.dependent_tasks if isinstance(task, Producer) and reviewer.should_review(task)]


def review_context(reviewer, label):
    """What a reviewer's agent needs to write the next round: the folder to make, and for each producer, by
    `label(producer)`, the name of its file and the fingerprint to write in it, read now, when the review starts.
    The folder of the last round where there is one."""
    folder = reviewer.review_folder
    count, fingerprints = folder.last_round, reviewer.get_fingerprints()
    return {
        "write": str(folder.round_path(count + 1)),
        # each file is named by the identity key of its producer
        "files": {label(p): {"file": f"{p.identity_key}.yaml", "fingerprint": fingerprints[p.identity_key]}
                  for p in reviewed(reviewer)},
        **({"review": str(folder.round_path(count))} if count else {}),
    }


def size(data):
    """The size of a part of a signal's context in bytes, as Winslow measures the whole
    (winslow.exceptions.signal_context)."""
    return len(json.dumps(data, ensure_ascii=False, default=str).encode("utf-8"))


def last_file(reviewer, producer):
    """The reviewer's file of the producer in its last round: None where it has none, or it cannot be read."""
    try:
        return reviewer.review_folder.last_file(producer.identity_key)
    except ReviewCycleError:
        return None


def producer_reviews(producer):
    """The last file of each reviewer of the producer, by the reviewer's key: where it sets `actioned` to leave its
    work as it is."""
    files = {}
    for reviewer in producer.reviewers:
        last = last_file(reviewer, producer)
        if last is not None:
            files[reviewer.identity_key] = str(last.path)
    return files


def reviewer_passed(reviewer):
    """True when the reviewer passed each producer it reviews, as the work stands now. A dependency holds back
    only a task's run, so a task that waits on a review asks this in its gate. A round that cannot be read is no
    passed round."""
    try:
        states = reviewer.review_states()
    except ReviewCycleError:
        return False
    return bool(states) and all(review.state is ReviewState.PASSED for review in states)


def not_passed(task, name):
    """The task's dependencies of that task name whose review has not passed the work as it stands."""
    return [t for t in task.dependent_tasks if t.get_name() == name and not reviewer_passed(t)]


def depended(task, kind):
    """The task's dependency of that class, or of that task name: the one instance its depends_on keeps."""
    return next(t for t in task.dependent_tasks
                if (t.get_name() == kind if isinstance(kind, str) else isinstance(t, kind)))
