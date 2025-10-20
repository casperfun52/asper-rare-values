import sqlite3
from datetime import date
DB='casper.db'
def add_rare(name,category,rarity,price,trend='stable',note=''):
    conn=sqlite3.connect(DB)
    c=conn.cursor()
    c.execute("INSERT INTO rares (name,category,rarity,price,trend,last_updated,note) VALUES (?,?,?,?,date('now'),?)",
              (name,category,rarity,price,note))
    conn.commit();conn.close()
    print('added',name)
def update_price(name,new_price):
    conn=sqlite3.connect(DB);c=conn.cursor()
    c.execute("SELECT id,price FROM rares WHERE name=?", (name,))
    row=c.fetchone()
    if not row: print('not found'); return
    rid,old=row
    c.execute("UPDATE rares SET price=?, last_updated=date('now') WHERE id=?", (new_price,rid))
    c.execute("INSERT INTO price_history (rare_id,date,price) VALUES (?,?,?)", (rid, date.today().isoformat(), new_price))
    conn.commit();conn.close()
    print('updated',name,old,'->',new_price)
