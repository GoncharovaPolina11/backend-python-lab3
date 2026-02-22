

from functions_module import (
    get_greeting,
    calculate_square,
    calculate_discount,
    calculate_sum,
    calculate_total,
    build_user_profile,
    calculate_square_sum,
    apply_operation,
    transform_value,
    execute_action,
    calculate_tax,
    generate_message,
    lambda_no_params,
    lambda_with_params,
    apply_lambda,
    create_multiplier,
    create_counter,
    create_power_function,
)


def main() -> None:
    print(get_greeting())
    print(calculate_square(4))
    print(calculate_discount(100))
    print(calculate_sum(5, 7))
    print(calculate_total(10, 20, 30))
    print(build_user_profile(name="Polina", role="Student"))
    print(calculate_square_sum(2, 3))

    print(apply_operation(3, 4, lambda x, y: x + y))
    print(transform_value(5, lambda x: x * 10))
    print(execute_action(lambda: "Action executed"))

    print(calculate_tax(1000))
    print(generate_message("polina"))

    print(lambda_no_params())
    print(lambda_with_params(3, 5))
    print(apply_lambda(10, lambda x: x - 3))

    multiplier = create_multiplier(3)
    print(multiplier(10))

    counter = create_counter()
    print(counter())
    print(counter())

    power_function = create_power_function(3)
    print(power_function(2))


if __name__ == "__main__":
    main()
