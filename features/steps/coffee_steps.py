from behave import *
from logic.coffee import Coffee

@given('имеется {milk:d} мл молока')
def step_impl(context, milk):
    context.coffee = Coffee(milk)

@given('капучино требует {milk:d} мл молока')
def step_impl(context, milk):
    context.required_milk = milk

@when('происходит приготовление капучино')
def step_impl(context):
    context.result = context.coffee.make_cappuccino(context.required_milk)

@then('должна появиться ошибка "{message}"')
def step_impl(context):
    assert context.result is False