import sys

class Book:
    def __init__(self, book_id, title, author, publisher, is_available=True, borrow_count=0):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.publisher = publisher
        self.is_available = is_available
        self.borrow_count = borrow_count

    def __str__(self):
        status = "可借" if self.is_available else "已借出"
        return f"ID: {self.book_id}, 书名: {self.title}, 作者: {self.author}, " \
               f"出版社: {self.publisher}, 状态: {status}, 借阅次数: {self.borrow_count}"

    def __repr__(self):
        return f"<Book ID={self.book_id}, Title='{self.title}'>"

class Library:
    def __init__(self):
        self.book_list = []
        self.borrow_records = {}

    def add_book(self, book_id, title, author, publisher):
        if any(book.book_id == book_id for book in self.book_list):
            print(f" 错误：图书ID {book_id} 已存在。")
            return False
        
        new_book = Book(book_id, title, author, publisher)
        self.book_list.append(new_book)
        print(f" 成功添加图书: {title} (ID: {book_id})。")
        return True

    def findbook_id(self, book_id):
        for book in self.book_list:
            if book.book_id == book_id:
                return book
        return None

    def query_books(self, query_type, keyword):
        results = []
        if query_type == "title":
            results = [book for book in self.book_list if keyword.lower() in book.title.lower()]
            print(f"按书名 '{keyword}' 模糊查询，找到 {len(results)} 本书。")
        elif query_type == "author":
            results = [book for book in self.book_list if book.author == keyword]
            print(f" 按作者 '{keyword}' 精确查询，找到 {len(results)} 本书。")
        else:
            print("无效的查询类型。")
            return []
        
        return results

    def modify_book(self, book_id, new_title=None, new_author=None, new_publisher=None):
        book = self.findbook_id(book_id)
        if book:
            if new_title: book.title = new_title
            if new_author: book.author = new_author
            if new_publisher: book.publisher = new_publisher
            print(f"成功修改图书ID {book_id} 的信息。")
            return True
        else:
            print(f"错误：未找到图书ID {book_id}。")
            return False

    def delete_book(self, book_id):
        book = self.findbook_id(book_id)
        if book:
            if not book.is_available:
                print(f"错误：图书ID {book_id} 已被借阅，无法删除。")
                return False
            
            self.book_list.remove(book)
            print(f"成功删除图书: {book.title} (ID: {book_id})。")
            return True
        else:
            print(f"错误：未找到图书ID {book_id}。")
            return False

    def borrow_book(self, book_id, borrower_name):
        book = self.findbook_id(book_id)
        if book:
            if book.is_available:
                book.is_available = False
                self.borrow_records[book_id] = borrower_name
                book.borrow_count += 1
                print(f"{borrower_name} 成功借阅图书: {book.title}。")
                return True
            else:
                current_borrower = self.borrow_records.get(book_id, "未知")
                print(f"错误：图书ID {book_id} 已被 {current_borrower} 借阅。")
                return False
        else:
            print(f"错误：未找到图书ID {book_id}。")
            return False

    def return_book(self, book_id):
        book = self.findbook_id(book_id)
        if book:
            if not book.is_available:
                book.is_available = True
                if book_id in self.borrow_records:
                    borrower = self.borrow_records.pop(book_id)
                    print(f"图书 {book.title} 归还成功。借阅人: {borrower}")
                else:
                    print(f"警告：图书 {book.title} 状态已更新，但在借阅记录中未找到对应条目。")
                return True
            else:
                print(f"错误：图书ID {book_id} 未被借出，无需归还。")
                return False
        else:
            print(f"错误：未找到图书ID {book_id}。")
            return False

    def advanced_query(self, publisher=None, is_available=None, sort_by=None):
        results = self.book_list
        
        if publisher:
            results = [book for book in results if book.publisher == publisher]
        
        if is_available is not None:
            results = [book for book in results if book.is_available == is_available]
            
        if sort_by == "book_id":
            results.sort(key=lambda book: book.book_id)
        elif sort_by == "title":
            results.sort(key=lambda book: book.title)
        
        print(f"高级查询，找到 {len(results)} 本符合条件的图书。")
        return results

    def getcurrent_records(self, borrower_name):
        borrowed_ids = [book_id for book_id, name in self.borrow_records.items() if name == borrower_name]
        
        if not borrowed_ids:
            print(f"ℹ {borrower_name} 当前没有借阅任何图书。")
            return []
            
        records = [self.findbook_id(book_id) for book_id in borrowed_ids]
        print(f"{borrower_name} 当前借阅了 {len(records)} 本书。")
        return records
def print_menu():
    print('\n--- 可用操作命令 ---')
    print('AddBook      (添加图书, 需要 ID, 书名, 作者, 出版社)')
    print('DelBook      (删除图书, 需要图书 ID)')
    print('BowBook      (借阅图书, 需要图书 ID, 借阅人姓名)')
    print('GiveBook     (归还图书, 需要图书 ID, 归还人姓名)')
    print('Query        (基础查询, 按书名或作者)')
    print('AdvQuery     (高级查询/排序)')
    print('Look         (查看所有图书)')
    print('exit         (退出系统)')
    print('---------------------')

if __name__ == '__main__':
    lib = Library()
    print_menu()

    while True:
        try:
            cont = input('请输入操作命令：').strip()

            if cont == 'AddBook':
                book_id = input('请输入图书ID：').strip().upper()
                Bname = input('请输入书名：').strip()
                author = input('请输入作者：').strip()
                publisher = input('请输入出版社：').strip()
                lib.add_book(book_id, Bname, author, publisher)

            elif cont == 'DelBook':
                book_id = input('请输入想要删除的图书ID：').strip().upper()
                lib.delete_book(book_id)
                
            elif cont == 'BowBook':
                Sname = input('请输入借书人姓名：').strip()
                book_id = input('请输入图书ID：').strip().upper()
                lib.borrow_book(book_id, Sname)

            elif cont == 'GiveBook':
                Sname = input('请输入还书人姓名：').strip() 
                book_id = input('请输入图书ID：').strip().upper()
                lib.return_book(book_id)
            
            elif cont == 'Query':
                query_choice = input('请选择查询类型 (1:书名模糊 / 2:作者精确): ').strip()
                if query_choice == '1':
                    keyword = input('请输入书名关键词：').strip()
                    results = lib.query_books('title', keyword)
                elif query_choice == '2':
                    keyword = input('请输入作者姓名：').strip()
                    results = lib.query_books('author', keyword)
                else:
                    print('请输入正确的查询类型 (1 或 2)！')
                    continue
                
                if results:
                    print('\n--- 查询结果 ---')
                    for book in results:
                        print(book)
            
            elif cont == 'AdvQuery':
                publisher = input('请输入出版社 (留空跳过): ').strip() or None
                available_choice = input('是否可借 (1:可借, 2:已借出, 留空跳过): ').strip()
                is_available = None
                if available_choice == '1':
                    is_available = True
                elif available_choice == '2':
                    is_available = False
                
                sort_by_choice = input('请选择排序 (1:ID, 2:书名, 留空跳过): ').strip()
                sort_by = None
                if sort_by_choice == '1':
                    sort_by = 'book_id'
                elif sort_by_choice == '2':
                    sort_by = 'title'

                results = lib.advanced_query(publisher=publisher, is_available=is_available, sort_by=sort_by)
                if results:
                    print('\n--- 高级查询结果 ---')
                    for book in results:
                        print(book)
                        
            elif cont == 'Look':
                if not lib.book_list:
                    print(' 图书馆当前没有图书。')
                else:
                    print(f'\n--- 所有图书列表 ---')
                    for book in lib.book_list:
                        print(book)
                        
            elif cont == 'Records':
                Sname = input('请输入借阅人姓名：').strip()
                lib.getcurrent_records(Sname)
            
            elif cont == 'Menu':
                print_menu()

            elif cont == 'exit':
                print('系统退出。')
                break
            elif cont == 'AddStudent' or cont == 'DelStudent':
                print('该系统功能不涉及学生账户管理，请使用 BowBook 和 GiveBook。')
            
            else:
                print('请输入正确的操作命令！')
                print_menu()

        except Exception as e:
             print(f' 输入或操作错误：{e}')