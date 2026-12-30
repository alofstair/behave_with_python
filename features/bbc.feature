Feature: BBC website

  Scenario: Home page loads
    Given I am on the BBC home page
    When I get the header text
    Then the header text contains "BBC"

  Scenario Outline: Navigate to <section>
    Given I am on the BBC home page
    When I go to the "<section>" section
    Then the URL contains "<path>"

    Examples:
      | section |path  |
      | News    |/news |
      | Sport   |/sport|

  Scenario: Get the weather for London
    Given I am on the BBC home page
    When I go to the "Weather" section
    And I search for "London, Greater London"
    And click on "London, Greater London" in the search results
    Then I see the weather for "London"

  @city
  Scenario: Get the weather from the map for Inverness
    Given I am on the BBC home page
    When I go to the "Weather" section
    And I click on "Inverness" on the city map
    Then I see the weather for "Inverness"

  @options
  Scenario: Get the weather from the map for Inverness
    Given I am on the BBC home page
    When I click on the more menu option  
 