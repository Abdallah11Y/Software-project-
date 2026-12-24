def delete_course(store,wid,code):
    with store.connection() as db:
        result=db.execute('DELETE FROM courses WHERE workspace=? AND code=?',(wid,code.strip().upper()))
        if result.rowcount!=1: raise ValueError('Course not found.')
