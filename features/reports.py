from io import BytesIO
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from models import StudentTracker

def generate_pdf(courses, semester_by_code=None):
    courses=list(courses); semester_by_code=semester_by_code or {}
    tracker=StudentTracker()
    for c in courses: tracker.add_course(c)
    buffer=BytesIO(); styles=getSampleStyleSheet()
    def p(value): return Paragraph(escape(str(value)),styles['BodyText'])
    rows=[[p(x) for x in ('Code','Course','Credits','Grade','Semester')]]
    for c in courses: rows.append([p(c.course_code),p(c.name),p(c.credit_hours),p(c.grade),p(semester_by_code.get(c.course_code,'Unassigned'))])
    table=Table(rows,colWidths=[72,155,48,48,110],repeatRows=1)
    table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dce9f5')),('GRID',(0,0),(-1,-1),0.4,colors.grey),('VALIGN',(0,0),(-1,-1),'TOP')]))
    story=[Paragraph('EduTrack Academic Report',styles['Title']),Paragraph(f'Cumulative GPA: {tracker.calculate_gpa():.2f}',styles['Heading2']),p(f'Total credit hours: {sum(c.credit_hours for c in courses)}'),Spacer(1,12),table]
    if not courses: story.append(p('No courses recorded.'))
    SimpleDocTemplate(buffer,title='EduTrack Academic Report').build(story)
    return buffer.getvalue()

def report_for_workspace(store,wid):
    with store.connection() as db:
        semesters={r['code']:r['semester'] for r in db.execute('SELECT code,semester FROM semester_courses WHERE workspace=?',(wid,))}
    return generate_pdf(store.courses(wid),semesters)
