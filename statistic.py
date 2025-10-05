class Stats():
    """отслеживание статистики"""
    def __init__(self):
        self.reset_stats()
        self.run_game=True
        self.high_score=0


    def reset_stats(self):
        """статистика изменяющ во время игры"""
        self.guns_left=2
        self.score=0
