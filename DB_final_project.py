from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QLineEdit, QTextEdit, QMessageBox, QStackedWidget,
    QComboBox  
)
import pyodbc
import sys

print("[LOG] Connecting to database...")
conn = pyodbc.connect(
    r'DRIVER={SQL Server};'
    r'SERVER=CHUANGBOYU;'
    r'DATABASE=DB_final_project;'
    r'UID=sa;PWD=A',
    autocommit=True
)
cursor = conn.cursor()
print("[LOG] Database connected successfully")

class BankApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("銀行系統 GUI")
        self.setMinimumSize(800, 600)
        
        # Store references to all input widgets
        self.inputs = {}
        self.confirm_buttons = {}
        
        self.init_ui()

    def init_ui(self):
        main_layout = QHBoxLayout()

        # Left panel - navigation buttons
        btn_layout = QVBoxLayout()
        btn_layout.addWidget(QLabel("功能選單:"))
        
        actions = [
            ("增加顧客", self.add_customer_page),
            ("開立帳戶", self.create_account_page),
            ("刪除帳戶", self.delete_account_page),
            ("存款", self.deposit_page),
            ("提款", self.withdraw_page),
            ("轉帳", self.transfer_page),
            ("查餘額", self.check_balance_page),
            ("查交易紀錄", self.transaction_history_page),
            
            ("查看所有帳戶", self.view_all_accounts_page)  
        ]
        
        for text, page_func in actions:
            btn = QPushButton(text)
            btn.clicked.connect(page_func)
            btn.setMinimumHeight(40)
            btn_layout.addWidget(btn)
        
        btn_layout.addStretch()

        # Center panel - stacked pages
        self.stack = QStackedWidget()
        self.create_pages()

        # Right panel - output
        result_layout = QVBoxLayout()
        result_layout.addWidget(QLabel("結果輸出："))
        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setMaximumWidth(300)
        result_layout.addWidget(self.output)

        # Add all layouts to main layout
        main_layout.addLayout(btn_layout, 1)
        main_layout.addWidget(self.stack, 2)
        main_layout.addLayout(result_layout, 1)
        
        self.setLayout(main_layout)

    def create_pages(self):
        # Page 0: Create Account
        page = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("開立帳戶"))
        
        self.inputs['create_customer'] = QLineEdit()
        self.inputs['create_amount'] = QLineEdit()
        
        layout.addWidget(QLabel("顧客 ID:"))
        layout.addWidget(self.inputs['create_customer'])
        layout.addWidget(QLabel("初始金額:"))
        layout.addWidget(self.inputs['create_amount'])
        
        self.confirm_buttons['create'] = QPushButton("確認")
        self.confirm_buttons['create'].clicked.connect(self.create_account)
        layout.addWidget(self.confirm_buttons['create'])
        
        self.created_account_label = QLabel("帳戶 ID 將顯示於此")
        layout.addWidget(self.created_account_label)
        layout.addStretch()
        
        page.setLayout(layout)
        self.stack.addWidget(page)

        # Page 1: Delete Account
        page = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("刪除帳戶"))
        
        self.inputs['delete_account'] = QLineEdit()
        self.inputs['delete_customer'] = QLineEdit()
        
        layout.addWidget(QLabel("帳戶 ID:"))
        layout.addWidget(self.inputs['delete_account'])
        layout.addWidget(QLabel("顧客 ID:"))
        layout.addWidget(self.inputs['delete_customer'])
        
        self.confirm_buttons['delete'] = QPushButton("確認")
        self.confirm_buttons['delete'].clicked.connect(self.delete_account)
        layout.addWidget(self.confirm_buttons['delete'])
        layout.addStretch()
        
        page.setLayout(layout)
        self.stack.addWidget(page)

        # Page 2: Deposit
        page = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("存款"))
        
        self.inputs['deposit_account'] = QLineEdit()
        self.inputs['deposit_amount'] = QLineEdit()
        
        layout.addWidget(QLabel("帳戶 ID:"))
        layout.addWidget(self.inputs['deposit_account'])
        layout.addWidget(QLabel("金額:"))
        layout.addWidget(self.inputs['deposit_amount'])
        
        self.confirm_buttons['deposit'] = QPushButton("確認")
        self.confirm_buttons['deposit'].clicked.connect(self.deposit)
        layout.addWidget(self.confirm_buttons['deposit'])
        layout.addStretch()
        
        page.setLayout(layout)
        self.stack.addWidget(page)

        # Page 3: Withdraw
        page = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("提款"))
        
        self.inputs['withdraw_account'] = QLineEdit()
        self.inputs['withdraw_amount'] = QLineEdit()
        
        layout.addWidget(QLabel("帳戶 ID:"))
        layout.addWidget(self.inputs['withdraw_account'])
        layout.addWidget(QLabel("金額:"))
        layout.addWidget(self.inputs['withdraw_amount'])
        
        self.confirm_buttons['withdraw'] = QPushButton("確認")
        self.confirm_buttons['withdraw'].clicked.connect(self.withdraw)
        layout.addWidget(self.confirm_buttons['withdraw'])
        layout.addStretch()
        
        page.setLayout(layout)
        self.stack.addWidget(page)

        # Page 4: Transfer
        page = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("轉帳"))
        
        self.inputs['transfer_from'] = QLineEdit()
        self.inputs['transfer_to'] = QLineEdit()
        self.inputs['transfer_amount'] = QLineEdit()
        
        layout.addWidget(QLabel("來源帳戶 ID:"))
        layout.addWidget(self.inputs['transfer_from'])
        layout.addWidget(QLabel("目標帳戶 ID:"))
        layout.addWidget(self.inputs['transfer_to'])
        layout.addWidget(QLabel("金額:"))
        layout.addWidget(self.inputs['transfer_amount'])
        
        self.confirm_buttons['transfer'] = QPushButton("確認")
        self.confirm_buttons['transfer'].clicked.connect(self.transfer)
        layout.addWidget(self.confirm_buttons['transfer'])
        layout.addStretch()
        
        page.setLayout(layout)
        self.stack.addWidget(page)

        # Page 5: Check Balance
        page = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("查餘額"))
        
        self.inputs['balance_account'] = QLineEdit()
        
        layout.addWidget(QLabel("帳戶 ID:"))
        layout.addWidget(self.inputs['balance_account'])
        
        self.confirm_buttons['balance'] = QPushButton("確認")
        self.confirm_buttons['balance'].clicked.connect(self.check_balance)
        layout.addWidget(self.confirm_buttons['balance'])
        layout.addStretch()
        
        page.setLayout(layout)
        self.stack.addWidget(page)

        # Page 6: Transaction History
        page = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("查交易紀錄"))
        
        # 帳戶ID查詢
        self.inputs['history_account'] = QLineEdit()
        layout.addWidget(QLabel("帳戶 ID (選填):"))
        layout.addWidget(self.inputs['history_account'])
        
        # 金額條件選擇
        from PySide6.QtWidgets import QComboBox
        self.inputs['amount_condition'] = QComboBox()
        self.inputs['amount_condition'].addItems(["不限制", "大於", "小於", "等於", "大於等於", "小於等於"])
        layout.addWidget(QLabel("金額條件:"))
        layout.addWidget(self.inputs['amount_condition'])
        
        # 金額值
        self.inputs['amount_value'] = QLineEdit()
        layout.addWidget(QLabel("金額值 (選填):"))
        layout.addWidget(self.inputs['amount_value'])
        
        self.confirm_buttons['history'] = QPushButton("確認")
        self.confirm_buttons['history'].clicked.connect(self.transaction_history)
        layout.addWidget(self.confirm_buttons['history'])
        layout.addStretch()
        
        page.setLayout(layout)
        self.stack.addWidget(page)

        # Page 7: Add Customer
        page = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("增加顧客"))
        
        self.inputs['customer_name'] = QLineEdit()
        self.inputs['customer_email'] = QLineEdit()
        self.inputs['customer_phone'] = QLineEdit()
        
        layout.addWidget(QLabel("顧客姓名:"))
        layout.addWidget(self.inputs['customer_name'])
        layout.addWidget(QLabel("電子郵件:"))
        layout.addWidget(self.inputs['customer_email'])
        layout.addWidget(QLabel("電話:"))
        layout.addWidget(self.inputs['customer_phone'])
        
        self.confirm_buttons['add_customer'] = QPushButton("確認")
        self.confirm_buttons['add_customer'].clicked.connect(self.add_customer)
        layout.addWidget(self.confirm_buttons['add_customer'])
        
        self.created_customer_label = QLabel("顧客 ID 將顯示於此")
        layout.addWidget(self.created_customer_label)
        layout.addStretch()
        
        page.setLayout(layout)
        self.stack.addWidget(page)

        # Page 8: View All Accounts (新增的調試頁面)
        page = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("查看所有帳戶"))
        
        view_btn = QPushButton("查看所有帳戶")
        view_btn.clicked.connect(self.view_all_accounts)
        layout.addWidget(view_btn)
        layout.addStretch()
        
        page.setLayout(layout)
        self.stack.addWidget(page)

    def show_msg(self, msg):
        print(f"[LOG] {msg}")
        self.output.append(msg)

    # Navigation methods
    def create_account_page(self): 
        self.stack.setCurrentIndex(0)
        self.clear_inputs(['create_customer', 'create_amount'])
        
    def delete_account_page(self): 
        self.stack.setCurrentIndex(1)
        self.clear_inputs(['delete_account', 'delete_customer'])
        
    def deposit_page(self): 
        self.stack.setCurrentIndex(2)
        self.clear_inputs(['deposit_account', 'deposit_amount'])
        
    def withdraw_page(self): 
        self.stack.setCurrentIndex(3)
        self.clear_inputs(['withdraw_account', 'withdraw_amount'])
        
    def transfer_page(self): 
        self.stack.setCurrentIndex(4)
        self.clear_inputs(['transfer_from', 'transfer_to', 'transfer_amount'])
        
    def check_balance_page(self): 
        self.stack.setCurrentIndex(5)
        self.clear_inputs(['balance_account'])
        

    def transaction_history_page(self): 
        self.stack.setCurrentIndex(6)
        self.clear_inputs(['history_account', 'amount_value'])
        if 'amount_condition' in self.inputs:
            self.inputs['amount_condition'].setCurrentIndex(0)  # 重置為"不限制"
        
    def add_customer_page(self): 
        self.stack.setCurrentIndex(7)
        self.clear_inputs(['customer_name', 'customer_email', 'customer_phone'])
        self.created_customer_label.setText("顧客 ID 將顯示於此")

    def view_all_accounts_page(self):
        self.stack.setCurrentIndex(8)

    def clear_inputs(self, input_keys):
        """Clear specified input fields when switching pages"""
        for key in input_keys:
            if key in self.inputs:
                self.inputs[key].clear()

    def create_account(self):
        try:
            customer_id_text = self.inputs['create_customer'].text().strip()
            initial_balance_text = self.inputs['create_amount'].text().strip()
            
            if not customer_id_text or not initial_balance_text:
                self.show_msg("❌ 請填寫所有欄位")
                return
                
            customer_id = int(customer_id_text)
            initial_balance = float(initial_balance_text)
            
            if initial_balance < 0:
                self.show_msg("❌ 初始金額不能為負數")
                return
                
            print(f"[LOG] Creating account for customer {customer_id} with balance {initial_balance}...")
            
            # Check if customer exists
            cursor.execute("SELECT customer_id FROM Customers WHERE customer_id = ?", (customer_id,))
            if not cursor.fetchone():
                self.show_msg("❌ 顧客 ID 不存在，請先新增顧客")
                return
            
            cursor.execute("SELECT MAX(account_id) FROM Accounts")
            row = cursor.fetchone()
            next_id = (row[0] + 1) if row[0] else 1
            
            cursor.execute("INSERT INTO Accounts (account_id, customer_id, balance) VALUES (?, ?, ?)",
                           (next_id, customer_id, initial_balance))
            
            # Verify insertion
            cursor.execute("SELECT account_id FROM Accounts WHERE account_id = ?", (next_id,))
            if cursor.fetchone():
                self.created_account_label.setText(f"✅ 新帳戶 ID: {next_id}")
                self.show_msg(f"✅ 帳戶開立成功，帳戶 ID: {next_id}")
            else:
                self.show_msg("❌ 帳戶創建失敗，請重試")
            
        except ValueError:
            self.show_msg("❌ 請輸入有效的數字")
        except Exception as e:
            self.show_msg(f"❌ 開戶失敗: {e}")
            print(f"[ERROR] Create account error: {e}")

    def delete_account(self):
        try:
            account_id_text = self.inputs['delete_account'].text().strip()
            customer_id_text = self.inputs['delete_customer'].text().strip()
            
            if not account_id_text or not customer_id_text:
                self.show_msg("❌ 請填寫所有欄位")
                return
                
            account_id = int(account_id_text)
            customer_id = int(customer_id_text)
            
            print(f"[LOG] Deleting account {account_id} for customer {customer_id}...")
            
            # Check if account exists and belongs to customer
            cursor.execute("SELECT balance FROM Accounts WHERE account_id = ? AND customer_id = ?", (account_id, customer_id))
            row = cursor.fetchone()
            
            if not row:
                self.show_msg("❌ 帳戶不存在或不屬於指定顧客")
                return
                
            if row[0] != 0:
                self.show_msg(f"❌ 帳戶餘額不為零 (${row[0]})，無法刪除")
                return
            
            # 暫時關閉 autocommit 以使用明確的事務控制
            conn.autocommit = False
            
            try:
                # 開始事務
                print("[LOG] Starting transaction for account deletion...")
                
                # 檢查並刪除相關交易記錄
                cursor.execute("SELECT COUNT(*) FROM Transactions WHERE account_id = ?", (account_id,))
                transaction_count = cursor.fetchone()[0]
                
                if transaction_count > 0:
                    print(f"[LOG] Deleting {transaction_count} transaction records...")
                    cursor.execute("DELETE FROM Transactions WHERE account_id = ?", (account_id,))
                    deleted_transactions = cursor.rowcount
                    print(f"[LOG] Actually deleted {deleted_transactions} transactions")
                    self.show_msg(f"ℹ️ 刪除 {deleted_transactions} 筆交易記錄")
                
                # 刪除帳戶
                print(f"[LOG] Deleting account {account_id}...")
                cursor.execute("DELETE FROM Accounts WHERE account_id = ? AND customer_id = ?", (account_id, customer_id))
                deleted_accounts = cursor.rowcount
                print(f"[LOG] Rows affected by account deletion: {deleted_accounts}")
                
                if deleted_accounts > 0:
                    # 提交事務
                    conn.commit()
                    print("[LOG] Transaction committed successfully")
                    self.show_msg("✅ 帳戶刪除成功")
                    
                    # 驗證刪除是否成功
                    cursor.execute("SELECT COUNT(*) FROM Accounts WHERE account_id = ?", (account_id,))
                    remaining_count = cursor.fetchone()[0]
                    if remaining_count == 0:
                        print("[LOG] Account deletion verified - account no longer exists")
                        self.show_msg("✅ 已驗證：帳戶已從資料庫中完全移除")
                    else:
                        print("[LOG] Warning: Account still exists after deletion!")
                        self.show_msg("⚠️ 警告：帳戶似乎仍存在於資料庫中")
                else:
                    conn.rollback()
                    print("[LOG] No rows were affected, rolling back")
                    self.show_msg("❌ 刪除失敗，沒有符合條件的帳戶")
                    
            except Exception as inner_e:
                conn.rollback()
                print(f"[ERROR] Transaction rolled back due to error: {inner_e}")
                raise inner_e
                
        except ValueError:
            self.show_msg("❌ 請輸入有效的數字")
        except Exception as e:
            try:
                conn.rollback()
            except:
                pass
            self.show_msg(f"❌ 刪除失敗: {e}")
            print(f"[ERROR] Delete account error: {e}")
        finally:
            # 重新啟用 autocommit
            conn.autocommit = True
            print("[LOG] Autocommit re-enabled")

    def view_all_accounts(self):
        """新增的功能：查看所有帳戶（用於調試）"""
        try:
            cursor.execute("SELECT account_id, customer_id, balance FROM Accounts ORDER BY account_id")
            rows = cursor.fetchall()
            
            if rows:
                self.show_msg("📋 所有帳戶列表：")
                for row in rows:
                    self.show_msg(f" - 帳戶ID: {row[0]}, 顧客ID: {row[1]}, 餘額: ${row[2]}")
            else:
                self.show_msg("❌ 沒有任何帳戶")
                
        except Exception as e:
            self.show_msg(f"❌ 查詢失敗: {e}")

    def deposit(self):
        try:
            account_id_text = self.inputs['deposit_account'].text().strip()
            amount_text = self.inputs['deposit_amount'].text().strip()
            
            if not account_id_text or not amount_text:
                self.show_msg("❌ 請填寫所有欄位")
                return
                
            aid = int(account_id_text)
            amt = float(amount_text)
            
            if amt <= 0:
                self.show_msg("❌ 存款金額必須大於零")
                return
                
            print(f"[LOG] Depositing {amt} to account {aid}...")
            
            # Check if account exists
            cursor.execute("SELECT account_id FROM Accounts WHERE account_id = ?", (aid,))
            if not cursor.fetchone():
                self.show_msg("❌ 帳戶不存在")
                return
            
            cursor.execute("UPDATE Accounts SET balance = balance + ? WHERE account_id = ?", (amt, aid))
            cursor.execute("INSERT INTO Transactions (account_id, type, amount) VALUES (?, 'deposit', ?)", (aid, amt))
            
            # Verify the update
            cursor.execute("SELECT balance FROM Accounts WHERE account_id = ?", (aid,))
            new_balance = cursor.fetchone()[0]
            self.show_msg(f"✅ 存款成功，金額: ${amt}，新餘額: ${new_balance}")
            
        except ValueError:
            self.show_msg("❌ 請輸入有效的數字")
        except Exception as e:
            self.show_msg(f"❌ 存款失敗: {e}")
            print(f"[ERROR] Deposit error: {e}")

    def withdraw(self):
        try:
            account_id_text = self.inputs['withdraw_account'].text().strip()
            amount_text = self.inputs['withdraw_amount'].text().strip()
            
            if not account_id_text or not amount_text:
                self.show_msg("❌ 請填寫所有欄位")
                return
                
            aid = int(account_id_text)
            amt = float(amount_text)
            
            if amt <= 0:
                self.show_msg("❌ 提款金額必須大於零")
                return
                
            print(f"[LOG] Attempting to withdraw {amt} from account {aid}...")
            
            cursor.execute("SELECT balance FROM Accounts WHERE account_id = ?", (aid,))
            row = cursor.fetchone()
            
            if not row:
                self.show_msg("❌ 帳戶不存在")
                return
                
            if row[0] < amt:
                self.show_msg(f"❌ 餘額不足，目前餘額: ${row[0]}")
                return
            
            cursor.execute("UPDATE Accounts SET balance = balance - ? WHERE account_id = ?", (amt, aid))
            cursor.execute("INSERT INTO Transactions (account_id, type, amount) VALUES (?, 'withdraw', ?)", (aid, amt))
            
            # Verify the update
            cursor.execute("SELECT balance FROM Accounts WHERE account_id = ?", (aid,))
            new_balance = cursor.fetchone()[0]
            self.show_msg(f"✅ 提款成功，金額: ${amt}，新餘額: ${new_balance}")
            
        except ValueError:
            self.show_msg("❌ 請輸入有效的數字")
        except Exception as e:
            self.show_msg(f"❌ 提款失敗: {e}")
            print(f"[ERROR] Withdraw error: {e}")

    def transfer(self):
        try:
            from_id_text = self.inputs['transfer_from'].text().strip()
            to_id_text = self.inputs['transfer_to'].text().strip()
            amount_text = self.inputs['transfer_amount'].text().strip()
            
            if not from_id_text or not to_id_text or not amount_text:
                self.show_msg("❌ 請填寫所有欄位")
                return
                
            from_id = int(from_id_text)
            to_id = int(to_id_text)
            amt = float(amount_text)
            
            if amt <= 0:
                self.show_msg("❌ 轉帳金額必須大於零")
                return
                
            if from_id == to_id:
                self.show_msg("❌ 來源帳戶和目標帳戶不能相同")
                return
                
            print(f"[LOG] Initiating transfer of {amt} from {from_id} to {to_id}...")
            
            # Check source account
            cursor.execute("SELECT balance FROM Accounts WHERE account_id = ?", (from_id,))
            from_row = cursor.fetchone()
            if not from_row:
                self.show_msg("❌ 來源帳戶不存在")
                return
                
            if from_row[0] < amt:
                self.show_msg(f"❌ 來源帳戶餘額不足，目前餘額: ${from_row[0]}")
                return
            
            # Check target account
            cursor.execute("SELECT account_id FROM Accounts WHERE account_id = ?", (to_id,))
            if not cursor.fetchone():
                self.show_msg("❌ 目標帳戶不存在")
                return

            # Perform transfer
            conn.autocommit = False
            
            try:
                cursor.execute("UPDATE Accounts SET balance = balance - ? WHERE account_id = ?", (amt, from_id))
                cursor.execute("UPDATE Accounts SET balance = balance + ? WHERE account_id = ?", (amt, to_id))
                cursor.execute("INSERT INTO Transactions (account_id, type, amount) VALUES (?, 'transfer_out', ?)", (from_id, amt))
                cursor.execute("INSERT INTO Transactions (account_id, type, amount) VALUES (?, 'transfer_in', ?)", (to_id, amt))

                conn.commit()
                self.show_msg(f"✅ 轉帳成功，金額: ${amt}")
            except Exception as inner_e:
                conn.rollback()
                raise inner_e
            
        except ValueError:
            self.show_msg("❌ 請輸入有效的數字")
        except Exception as e:
            try:
                conn.rollback()
            except:
                pass
            self.show_msg(f"❌ 轉帳失敗: {e}")
        finally:
            conn.autocommit = True

    def check_balance(self):
        try:
            account_id_text = self.inputs['balance_account'].text().strip()
            
            if not account_id_text:
                self.show_msg("❌ 請輸入帳戶 ID")
                return
                
            aid = int(account_id_text)
            print(f"[LOG] Checking balance for account {aid}...")
            
            cursor.execute("SELECT balance FROM Accounts WHERE account_id = ?", (aid,))
            row = cursor.fetchone()
            
            if row:
                self.show_msg(f"💰 帳戶 {aid} 餘額: ${row[0]}")
            else:
                self.show_msg("❌ 查無帳戶")
                
        except ValueError:
            self.show_msg("❌ 請輸入有效的帳戶 ID")
        except Exception as e:
            self.show_msg(f"❌ 查詢失敗: {e}")

    def transaction_history(self):
        try:
            account_id_text = self.inputs['history_account'].text().strip()
            amount_condition = self.inputs['amount_condition'].currentText()
            amount_value_text = self.inputs['amount_value'].text().strip()
            
            # 建構查詢條件
            where_conditions = []
            params = []
            
            # 帳戶ID條件
            if account_id_text:
                try:
                    aid = int(account_id_text)
                    where_conditions.append("account_id = ?")
                    params.append(aid)
                    
                    # 檢查帳戶是否存在
                    cursor.execute("SELECT account_id FROM Accounts WHERE account_id = ?", (aid,))
                    if not cursor.fetchone():
                        self.show_msg("❌ 帳戶不存在")
                        return
                except ValueError:
                    self.show_msg("❌ 請輸入有效的帳戶 ID")
                    return
            
            # 金額條件
            if amount_condition != "不限制" and amount_value_text:
                try:
                    amount_value = float(amount_value_text)
                    
                    if amount_condition == "大於":
                        where_conditions.append("amount > ?")
                    elif amount_condition == "小於":
                        where_conditions.append("amount < ?")
                    elif amount_condition == "等於":
                        where_conditions.append("amount = ?")
                    elif amount_condition == "大於等於":
                        where_conditions.append("amount >= ?")
                    elif amount_condition == "小於等於":
                        where_conditions.append("amount <= ?")
                    
                    params.append(amount_value)
                except ValueError:
                    self.show_msg("❌ 請輸入有效的金額")
                    return
            elif amount_condition != "不限制" and not amount_value_text:
                self.show_msg("❌ 請輸入金額值")
                return
            
            # 如果沒有任何條件，提示用戶
            if not where_conditions:
                self.show_msg("❌ 請至少輸入一個查詢條件（帳戶ID或金額條件）")
                return
            
            # 建構完整的SQL查詢
            base_query = "SELECT account_id, type, amount, txn_date FROM Transactions"
            if where_conditions:
                query = f"{base_query} WHERE {' AND '.join(where_conditions)} ORDER BY txn_date DESC"
            else:
                query = f"{base_query} ORDER BY txn_date DESC"
            
            print(f"[LOG] Executing query: {query} with params: {params}")
            cursor.execute(query, params)
            rows = cursor.fetchall()
            
            if rows:
                # 顯示查詢條件
                condition_desc = []
                if account_id_text:
                    condition_desc.append(f"帳戶ID: {account_id_text}")
                if amount_condition != "不限制" and amount_value_text:
                    condition_desc.append(f"金額{amount_condition}: {amount_value_text}")
                
                self.show_msg(f"📜 交易紀錄查詢結果 ({', '.join(condition_desc)})：")
                self.show_msg(f"共找到 {len(rows)} 筆交易記錄")
                
                for r in rows:
                    transaction_type_chinese = {
                        'deposit': '存款',
                        'withdraw': '提款', 
                        'transfer_in': '轉入',
                        'transfer_out': '轉出'
                    }.get(r.type, r.type)
                    
                    self.show_msg(f" - 帳戶{r.account_id}: {transaction_type_chinese} ${r.amount} ({r.txn_date})")
            else:
                self.show_msg("❌ 沒有符合條件的交易紀錄")
                
        except Exception as e:
            self.show_msg(f"❌ 查詢失敗: {e}")
            print(f"[ERROR] Transaction history error: {e}")

    def add_customer(self):
        try:
            name = self.inputs['customer_name'].text().strip()
            email = self.inputs['customer_email'].text().strip()
            phone = self.inputs['customer_phone'].text().strip()
            
            if not name or not email or not phone:
                self.show_msg("❌ 請填寫所有欄位")
                return
                
            print("[LOG] Adding new customer...")
            
            # Get the next customer ID
            cursor.execute("SELECT MAX(customer_id) FROM Customers")
            row = cursor.fetchone()
            next_customer_id = (row[0] + 1) if row[0] else 1
            
            # Insert customer with specific ID
            cursor.execute("INSERT INTO Customers (customer_id, name, email, phone) VALUES (?, ?, ?, ?)",
                           (next_customer_id, name, email, phone))
            
            # Verify insertion
            cursor.execute("SELECT customer_id FROM Customers WHERE customer_id = ?", (next_customer_id,))
            if cursor.fetchone():
                self.created_customer_label.setText(f"✅ 新顧客 ID: {next_customer_id}")
                self.show_msg(f"✅ 顧客新增成功，ID: {next_customer_id}")
            else:
                self.show_msg("❌ 顧客新增失敗，請重試")
            
        except Exception as e:
            self.show_msg(f"❌ 顧客新增失敗: {e}")
            print(f"[ERROR] Add customer error: {e}")

if __name__ == '__main__':
    print("[LOG] Launching application...")
    app = QApplication(sys.argv)
    window = BankApp()
    window.show()
    sys.exit(app.exec())