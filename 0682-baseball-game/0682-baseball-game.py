class Solution:
    def calPoints(self, operations: list[str]) -> int:
        Final_scores = []

        for i in operations:
            match i:

                case "+":
                    Final_scores.append(sum(Final_scores[-2:
                    ]))

                case "D":
                    Final_scores.append(2*(Final_scores[-1]))

                case "C":
                    Final_scores.pop()

                case _:
                    Final_scores.append(int(i))
            
            
        return (sum(Final_scores))