# behave_with_python

To run tests use something like 
poetry run behave features/bbc.feature  -f allure_behave.formatter:AllureFormatter -o allure-results -f pretty --no-capture --tags=@options -D headed=true

`features/bbc.feature` is where the feature is.

`--tags=@options` this is the tag being run 

`-D headed=true` this'll open the browser when the test runs 


`m -rf allure-results`  - clears all results from allure 

`allure serve allure-results` - runs the allure results and these are displayed in a browser.