# chenile-javadoc
This contains the pom to build a unified Javadoc for Chenile. 
The working POM follows the next development version of Chenile. Publish the released
API docs by running the `Deploy Javadoc` workflow with a released tag, for example
`gh workflow run deploy-javadoc.yml -f version=2.1.36`. Pushing a `2.*` release tag
also publishes that tag. The workflow verifies the release tag and prepares a temporary aggregation POM
against that published framework version. It uses the current documentation
configuration without changing the development POM. Development branch pushes do
not publish Javadocs.

API sources are downloaded from Maven Central. Publish documentation only after
all artifacts for the selected release are available there. The working parent
version can advance independently; `prepare-release.py` writes its release POM
under `target/release-project` and leaves the working POM untouched.

## About Chenile

Chenile is an open source framework for creating Micro services using Java and Spring Boot. 
Please check the details out at https://chenile.org

It provides an interception framework to decouple functional and non-functional requirements.
Chenile avoids the need to write repetitive code. It encourages modular coding best practices. 

In addition to creating REST services, Chenile services can also be used to create event processors, 
schedulers (with quartz), a file watcher etc. without the need for rewriting the code. 

Chenile has a state machine and an orchestration engine.  

The orchestration engine is internally used by Chenile to provide an interception framework that helps in 
disinter-mediating traffic irrespective of the incoming protocol (HTTP, message etc.)

Hence Chenile also serves like an IN-VM message bus. Chenile also facilitates easy swagger documentation 
(using Spring doc). 
Chenile allows the development of Cucumber based BDD tests with most of the plumbing already in place.
Chenile also is integrated with [keycloak](https://www.keycloak.org/) for security. 

Finally, Chenile ships with its own code generators to ease the development of micro services. 
Please see [Code Generation Repository](https://github.com/rajakolluru/chenile-gen) for more information 
about the code generator.


