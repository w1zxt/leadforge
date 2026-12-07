import csv
import sqlite3
from urllib.parse import urlsplit

STATUSES = ('new', 'qualified', 'contacted', 'won', 'lost')


def domain(value):
    value = value.strip()
    u = urlsplit(value if '://' in value else 'https://' + value)
    if u.scheme not in ('http', 'https') or not u.hostname or u.username or u.password:
        raise ValueError('Invalid organization website')
    host = u.hostname.lower().rstrip('.')
    if '.' not in host:
        raise ValueError('Expected a domain')
    return host.removeprefix('www.')


class Store:
    def __init__(self, path):
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        self.db.execute("""CREATE TABLE IF NOT EXISTS leads (
            domain TEXT PRIMARY KEY, name TEXT NOT NULL, industry TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'new', notes TEXT NOT NULL DEFAULT '')""")
        self.db.commit()

    def import_csv(self, path):
        count = 0
        with open(path, newline='', encoding='utf-8-sig') as file, self.db:
            for row in csv.DictReader(file):
                host = domain(row['website'])
                name = row['name'].strip()
                if not name:
                    raise ValueError('Missing organization name')
                cur = self.db.execute('INSERT OR IGNORE INTO leads(domain,name,industry,notes) VALUES(?,?,?,?)',
                    (host, name, row.get('industry', ''), row.get('notes', '')))
                count += cur.rowcount
        return count

    def list(self, query='', status=None):
        rows = self.db.execute('SELECT * FROM leads ORDER BY name COLLATE NOCASE').fetchall()
        return [dict(r) for r in rows if (not status or r['status'] == status)
                and query.casefold() in (' '.join([r['name'], r['domain'], r['industry'], r['notes']])).casefold()]

    def status(self, website, status):
        if status not in STATUSES:
            raise ValueError('Unknown status')
        with self.db:
            cursor = self.db.execute('UPDATE leads SET status=? WHERE domain=?', (status, domain(website)))
            if not cursor.rowcount:
                raise ValueError('Organization not found')

    def export(self, path):
        with open(path, 'x', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=['domain','name','industry','status','notes'])
            writer.writeheader()
            for row in self.list():
                writer.writerow({k: "'" + v if v.lstrip().startswith(('=', '+', '-', '@')) else v for k,v in row.items()})
