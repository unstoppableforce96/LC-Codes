class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        # Get all radiant party guys into r, dire guys to d queue
        dire = deque()
        radiant = deque()
        for i in range(len(senate)):
            if senate[i] == 'R':
                radiant.append(i)
            else:
                dire.append(i)
        # Simulate the process as long as both queues have members
        # if either queue becomes empty we can stop
        while dire and radiant:
            if dire[0] < radiant[0]:
                radiant.popleft()
                dire.append(dire.popleft() + len(senate))
            else:
                dire.popleft()
                radiant.append(radiant.popleft() + len(senate))
        return "Radiant" if radiant else "Dire"