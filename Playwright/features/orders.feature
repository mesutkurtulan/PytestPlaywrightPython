Feature: Orders
  Tests related to orders

  Scenario Outline: Verify Order success message shown in detail page
    Given User place the item order with <username> and <password>
    And User is on the landing page
    When User login to portal with <username> and <password>
    And User navigate to orders page
    And User select the orderId
    Then User see order message is successfully displayed

    Examples:
      | username                      | password    |
      | kenton.kuzey@minuteafter.com  | Test123.    |
      | rahulshetty@gmail.com         | Iamking@000 |
      | anshita@gmail.com             | Iamking@000 |