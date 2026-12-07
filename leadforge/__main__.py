import argparse
import json
from .store import Store, STATUSES


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--db', default='leads.db')
    sub = p.add_subparsers(dest='command', required=True)
    imp = sub.add_parser('import')
    imp.add_argument('file')
    ls = sub.add_parser('list')
    ls.add_argument('--query', default='')
    ls.add_argument('--status', choices=STATUSES)
    st = sub.add_parser('status')
    st.add_argument('website')
    st.add_argument('status', choices=STATUSES)
    ex = sub.add_parser('export')
    ex.add_argument('file')
    a = p.parse_args()
    store = Store(a.db)
    try:
        if a.command == 'import':
            print('Imported:', store.import_csv(a.file))
        elif a.command == 'list':
            print(json.dumps(store.list(a.query, a.status), indent=2, ensure_ascii=True))
        elif a.command == 'status':
            store.status(a.website, a.status)
        else:
            store.export(a.file)
    except (OSError, ValueError, KeyError) as e:
        p.exit(1, str(e) + '\n')
    finally:
        store.db.close()


if __name__ == '__main__':
    main()
