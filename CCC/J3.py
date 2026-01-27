def bronze_count(scores):
    sorted_scores = sorted(set(scores), reverse=True)
    bronze_score = sorted_scores[2]
    bronze_count = scores.count(bronze_score)
    return bronze_score, bronze_count

N = int(input())
participant_scores = [int(input()) for _ in range(N)]

bronze_score, bronze_count = bronze_count(participant_scores)
print(f"{bronze_score} {bronze_count}")
