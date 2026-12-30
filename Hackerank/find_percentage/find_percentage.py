if __name__ == '__main__':
    n = int(input())
    student_marks = {}
    for _ in range(n):
        name, *line = input().split()
        scores = list(map(float, line))
        student_marks[name] = scores
    query_name = input()
    if query_name in student_marks:
        marks= student_marks[query_name]
        total=0
        for i in marks:
            total=total +i
        avg_score=total/3
        print(f"{avg_score:.2f}")