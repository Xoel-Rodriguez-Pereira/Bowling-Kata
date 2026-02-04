class ScoreCard:

    def __init__(self, scoreCard):
        self.scoreCard = list(scoreCard)
        self.LAST_FRAME = 10
        self.score = 0
        self.frames = {}
        self.frameLenght = 2
        self.previusRolls = ['-']
        self.THROWS = {
            '-': 0,
            '1': 1,
            '2': 2,
            '3': 3,
            '4': 4,
            '5': 5,
            '6': 6,
            '7': 7,
            '8': 8,
            '9': 9,
            '/': 10,
            'X': 10,
        }

    def calculateScore(self):

        PENULTIMATE_THROW = -2
        LAST_THROW = -1
        STRIKE = 'X'
        SPARE = '/'
        for roll in self.scoreCard:
            self.score += self.THROWS[roll]

            if roll == SPARE:
                self.score -= self.THROWS[self.previusRolls[LAST_THROW]]

            if  self.previusRolls[LAST_THROW] == SPARE:
                self.score += self.THROWS[roll]
                
            if  STRIKE in self.previusRolls[PENULTIMATE_THROW:]:
                self.score += self.THROWS[roll] * self.previusRolls[PENULTIMATE_THROW:].count('X')

            self.previusRolls += roll
        return self.score
    
if __name__ == '__main__':
    pins = "XX9-9-9-9-9-9-9-9-"
    total = 120
    scoreCard = ScoreCard(pins)
    assert scoreCard.calculateScore() == total