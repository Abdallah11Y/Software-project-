import sqlite3

def add_rule(store,wid,target,required):
    target,required=target.strip().upper(),required.strip().upper()
    if not target or not required or target==required: raise ValueError('Enter two distinct course codes.')
    with store.connection() as db:
        # Reject direct and transitive cycles in the catalog.
        reachable=db.execute("""
          WITH RECURSIVE reach(code) AS (
            SELECT ? UNION SELECT p.required FROM prerequisites p JOIN reach r ON p.target=r.code WHERE p.workspace=?
          ) SELECT 1 FROM reach WHERE code=?
        """,(required,wid,target)).fetchone()
        if reachable: raise ValueError('Prerequisite cycle is not allowed.')
        try: db.execute('INSERT INTO prerequisites VALUES (?,?,?)',(wid,target,required))
        except sqlite3.IntegrityError as e: raise ValueError('Rule already exists.') from e

def check_eligibility(store,wid,target):
    with store.connection() as db:
        rows=db.execute('SELECT required FROM prerequisites WHERE workspace=? AND target=? ORDER BY required',(wid,target.strip().upper())).fetchall()
    grades={c.course_code:c.grade for c in store.courses(wid)}
    return {r['required']:('missing' if r['required'] not in grades else 'failed' if grades[r['required']]=='F' else 'passed') for r in rows}
