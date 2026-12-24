from webcore import validated_course

def edit_course(store, wid, code, name, hours, grade):
    c = validated_course(code, name, hours, grade)
    with store.connection() as db:
        result = db.execute('UPDATE courses SET name=?, hours=?, grade=? WHERE workspace=? AND code=?',
                            (c.name,c.credit_hours,c.grade,wid,c.course_code))
        if result.rowcount != 1: raise ValueError('Course not found.')
