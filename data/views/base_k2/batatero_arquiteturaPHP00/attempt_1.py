from plantuml import PlantUML

diagram = r"""@startuml
skinparam backgroundColor #ffffff
skinparam component {
    BackgroundColor<<Controller>> #cfe2f3
    BackgroundColor<<Model>> #d9ead3
    BackgroundColor<<View>> #f4cccc
    BackgroundColor<<Framework>> #d0e0e3
    BackgroundColor<<Data>> #e6e6e6
    BackgroundColor<<Entity>> #fff2cc
    BorderColor #333333
    ArrowColor #333333
}

title PHP Arquitetura MVC - CodeIgniter 2.1.3 + Doctrine ORM

rectangle "Client Browser" {
    component "HTML Form" as Form
}

rectangle "Web Layer (CodeIgniter 2.1.3)" {
    component<<Controller>> "ctusuario" as C
    rectangle "CI Framework" {
        component "CodeIgniter Core" as CI
        component "Form Validation" as FV
        component "Session" as SESS
        component "View Loader" as VL
    }
}

rectangle "Model Layer" {
    component "UsuarioFacade" as Facade
    rectangle "Models/Entities" {
        component<<Entity>> "Usuario" as Ent
    }
    rectangle "Models/DAO" {
        component "GenericDAO" as DAO
        component "FactoryDAO" as FDAO
    }
    rectangle "Models/business" {
        component "UsuarioBusiness" as Bus
    }
}

rectangle "View Layer" {
    component "salvar.php" as V1
    component "welcome_message.php" as V2
}

rectangle "Persistence" {
    component "Doctrine ORM 2.3.2" as Doctrine
    database "MySQL contador" as DB
}

Form --> C : POST usNome/usSalario
C --> FV : validates
C --> SESS : flash data
C --> Facade : persistirUsuario()
C --> Bus : somaSalarioFuncionarios()
Facade --> Ent : domain object
Facade --> Bus : delegates
Bus --> DAO : create/get entity
DAO --> Doctrine : EntityManager
DAO --> DB : SQL
Ent --> DB : mapped fields
V1 --> C : renders form
C --> V1 : returns HTML
C --> V2 : welcome
@enduml
"""

# Generate and render the diagram
puml = PlantUML()
result = puml.render(diagram)
print(result)