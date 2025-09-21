from behave import *
from logic.atm import Atm

@given('баланс счёта равен {amount:d}')
def step_impl(context, amount):
    context.atm = Atm(amount)

@when('происходит попытка снять {amount:d}')
def step_impl(context, amount):
    context.result = context.atm.withdraw(amount)

@then('снятие должно быть отклонено')
def step_impl(context):
    assert context.result is False

@then('баланс счета должен остаться {amount:d}')
def step_impl(context, amount):
    assert context.atm.balance == amount