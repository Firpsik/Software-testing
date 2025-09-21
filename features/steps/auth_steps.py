from behave import *
from logic.auth import Auth

@given('существует пользователь с логином "{username}"')
def step_impl(context, username):
    context.username = username

@given('правильный пароль "{password}"')
def step_impl(context, password):
    context.auth = Auth(context.username, password)

@when('ввожу неверный пароль "{password}"')
def step_impl(context, password):
    context.auth.login(password)

@then('аккаунт должен быть заблокирован')
def step_impl(context):
    assert context.auth.locked is True