Feature: Website

  Scenario: Page has the right title
    Given I open "https://example.com"
    Then the title is "Example Domain"
