"""The single approved notebook for each course part and extended application."""
LESSONS = ['01-introduction-to-r', '02-descriptive-statistics']
SUPERSTORE = ['practical-01-categorical-business-data', 'practical-02-numerical-business-data',
              'practical-03-association-and-groups']
EXTENDED = ['case-01-springville-herald', 'case-02-oxford-cereal', 'case-03-retail-display',
            'case-04-perfect-parachute', 'case-05-mountain-states-potato', 'case-06-harnswell-quality']
DOCUMENTS = ([('lessons', n) for n in LESSONS]
             + [('extended-cases', n) for n in EXTENDED]
             + [('extended-cases/superstore', n) for n in SUPERSTORE])
NAVIGATION_PAGES = ['index', 'course/part-1', 'course/part-2', 'course/part-3', 'course/part-4',
                    'extended-cases/index', 'extended-cases/superstore/index']
# Reveal.js slide decks whose R chunks are exported as a plain script (Parts 4.2 and 4.3).
# (6 December 2026: Part 4 is three sub-parts, each with one slides PDF and one R script;
# the combined Part 4 lecture notes are archived.)
SLIDE_R = ['04-2-hypothesis-testing', '04-3-regression']
R_CODE_DOWNLOADS = [name+'.R' for _, name in DOCUMENTS] + [name+'.R' for name in SLIDE_R]
STUDENT_PROJECT_ZIP = 'applied-statistics-positron.zip'

# PowerPoint-authored parts (6 December 2026). Drop the newest .pptx and its companion
# .R into decks/pptx/ (ignored by Git). scripts/publish.py picks the newest file whose name
# starts with the prefix, exports the PDF and copies the script to decks/<topic>/<topic>.pdf/.R.
# (topic folder, course part, title, file-name prefix in decks/pptx/)
DECKS = [
    ('probability-distributions', '3', 'Introduction to probability distributions', 'Part 2.1 - '),
    ('estimation', '4.1', 'Introduction to estimation', 'Part 2.2 - '),
]
DECK_FILES = [f'decks/{topic}/{topic}{ext}' for topic, *_ in DECKS for ext in ('.pdf', '.R')]
