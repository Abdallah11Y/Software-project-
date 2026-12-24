from webcore import validated_course

def predict_gpa(courses,future):
    planned=[validated_course(f'F{i}','Hypothetical',hours,grade) for i,(hours,grade) in enumerate(future)]
    all_courses=list(courses)+planned
    hours=sum(c.credit_hours for c in all_courses)
    return round(sum(c.credit_hours*c.get_grade_points() for c in all_courses)/hours,2) if hours else 0.0
