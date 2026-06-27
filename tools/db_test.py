import sys
from pathlib import Path

# 确保项目根在 sys.path，以便能导入项目内模块
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from borrow import get_borrow_details, get_record_by_id, update_borrow_record
import db

def main():
    try:
        rows = get_borrow_details()
    except Exception as e:
        print('GET_BORROW_DETAILS_ERROR', e)
        return

    print('BORROW_COUNT', len(rows))

    if not rows:
        print('NO_ROWS')
        return

    print('SAMPLE_ROWS', rows[:3])

    rid = rows[0][0]

    try:
        rec = get_record_by_id(rid)
        print('RECORD', rec)
    except Exception as e:
        print('GET_RECORD_ERROR', e)
        return

    # 调用 update_borrow_record 使用相同值（应无变化）
    try:
        update_borrow_record(rid, rec[1], rec[2], rec[3], rec[4], rec[5])
        print('UPDATE_CALL_OK')
    except Exception as e:
        print('UPDATE_CALL_ERROR', e)

    # 测试原生 DELETE SQL 并回滚，确保删除 SQL 本身可执行
    try:
        db.cursor.execute("DELETE FROM BorrowRecord WHERE RecordID=?", (rid,))
        db.conn.rollback()
        print('DELETE_SQL_ROLLBACK_OK')
    except Exception as e:
        print('DELETE_SQL_ERROR', e)

if __name__ == '__main__':
    main()
