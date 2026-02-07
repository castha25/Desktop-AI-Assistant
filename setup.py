from db import create_current_user_table, create_users_table, add_user

create_users_table()
create_current_user_table()
add_user("admin", "1234")


print("Database setup complete!")

