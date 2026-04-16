class ScoreCard:

    def __init__(self, scoreCard):
        self.scoreCard = list(scoreCard)
        self.LAST_FRAME = 10
        self.score = 0
        self.frames = {}
        self.frameLenght = 2
        self.STRIKE = 'X'
        self.SPARE = '/'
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
        doubleScoreThrows = 0
        extraThrowsLenght = 22 - self.scoreCard.count(STRIKE)
        for roll in self.scoreCard:
            self.score += self.THROWS[roll]
            
            if doubleScoreThrows > 0:
                if  self.previusRolls[LAST_THROW] == SPARE:
                    self.score += self.THROWS[roll]
                    
                if  STRIKE in self.previusRolls[PENULTIMATE_THROW:]:
                    self.score += self.THROWS[roll] * self.previusRolls[PENULTIMATE_THROW:].count(STRIKE)
            
            doubleScoreThrows -= 1
            
            if roll == SPARE:
                    self.score -= self.THROWS[self.previusRolls[LAST_THROW]]
                    
            if len(self.previusRolls) < extraThrowsLenght:
                if roll == SPARE:
                      doubleScoreThrows = 1

                if roll == STRIKE:
                    doubleScoreThrows = 2
            
            
            self.previusRolls += roll

        
        return self.score
    

    def _splitFrames(self):
        index = 0
        frames = []
        while index <= 18:
            if self.scoreCard[index] == self.STRIKE:
                frames += [(self.THROWS[self.STRIKE])]
                index += 2

            else:
                frames += [(self.THROWS[self.scoreCard[index]], self.THROWS[self.scoreCard[index + 1]])]
                index += 2





if __name__ == '__main__':
    pins = "XXXXXXXXXXXX"
    total = 300
    scoreCard = ScoreCard(pins)
    assert scoreCard.calculateScore() == total

    pins = "8/549-XX5/53639/9/X"
    total = 149
    scoreCard = ScoreCard(pins)
    assert scoreCard.calculateScore() == total

