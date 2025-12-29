class FeedbackLoop:
    def improve(self, score, threshold=0.7):
        return score >= threshold
