变更日志

- 2026-06-27: 改进 UI 与 CRUD 支持
  - 在 `ui/main_window.py` 中：
    - 为 `borrows` 的新增/修改窗口将“读者/图书”字段改为下拉选择（显示 `ID - 名称`），并从 `reader.get_all_readers()` 与 `book.get_all_books()` 获取选项。
    - 修改 `save_borrow` 与 `update_borrow_data`，使用 `_extract_int` 从下拉或文本中解析 ID，兼容多种输入格式。
    - 导入并使用 `get_all_books()` 以获取图书下拉选项。
  - 修复 `tools/ui_auto_test.py` 中临时 Entry 对象的 `get()` 签名与测试数据，使自动化 UI 测试通过（使用内存 mock，不会修改真实 DB）。

测试说明

- 运行 `tools/ui_auto_test.py` 会在内存 mock 环境中验证 books/readers/publishers/categories/borrows 的新增/修改/删除路径，当前已验证通过。

注意

- 改动已提交到本地 Git 仓库。若要推送到远程仓库，请运行 `git push`（若已配置）。
