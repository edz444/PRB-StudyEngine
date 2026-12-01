# Connect-the-dots multiple choice, placed two lessons after the material they use.
# uses = the lesson numbers (in this lecture) the question draws on; it lands at lesson max(uses)+2. ans = index of the right option.
Q = [
dict(lec='l1', uses=[0, 1], q='A drug locks the switch from the first lesson in its on state. What happens to the output?',
  opts=['It stays on, because the switch can no longer turn off', 'It stops, because the switch can no longer receive a signal', 'It is unchanged, because lecture 2 uses a different switch', 'It rises briefly, then falls once the drug is cleared', 'It stops, because the drug blocks the receptor itself'], ans=0,
  ex='A switch stuck on keeps passing the signal along, so everything downstream stays on.'),
]
