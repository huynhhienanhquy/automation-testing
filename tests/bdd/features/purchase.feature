Feature: Purchase a Toolshop product

  Scenario Outline: An isolated customer places a cash-on-delivery order
    Given a signed-in practice customer is viewing the catalog
    When the customer searches for "<keyword>"
    And adds <quantity> of a matching product to the cart
    And checks out using cash on delivery
    Then the store confirms the order with an invoice number

    Examples:
      | keyword | quantity |
      | pliers  | 1        |
      | hammer  | 2        |
