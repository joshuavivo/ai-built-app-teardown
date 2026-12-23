"""Run each attack in exploits.py on the app before and after the fixes. Run: python3 demo.py"""
import after
import before
import exploits

ATTACKS = [
    ("take the payment secret key from the page", exploits.f1_secret_in_browser),
    ("log in as the owner without a password", exploits.f2_forged_session),
    ("read another customer's booking", exploits.f3_read_someone_elses_booking),
    ("list every booking from the search box", exploits.f4_sql_injection_in_search),
    ("pay 1 cent for an $85 groom", exploits.f5_pick_your_own_price),
    ("download the customer list", exploits.f6_open_admin_export),
    ("guess a password 25 times in a row", exploits.f7_unlimited_password_guesses),
    ("crack a password from a leaked database", exploits.f8_offline_cracking),
    ("make an error show the code", exploits.f9_stack_trace_leak),
]


def result(make_app, attack):
    app = make_app()
    try:
        return "WORKED" if attack(app) else "blocked"
    finally:
        app.close()


def main():
    print(f"    {'attack':<43}before    after")
    for number, (label, attack) in enumerate(ATTACKS, 1):
        print(f"F{number}  {label:<43}{result(before.make_app, attack):<10}{result(after.make_app, attack)}")


if __name__ == "__main__":
    main()
