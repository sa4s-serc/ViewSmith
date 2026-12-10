from plantuml import PlantUML

diagram = r"""@startuml
!pragma layout smetaview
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

title PHP Arquitetura MVC - CodeIgniter 2.1.3 + Doctrine ORM (batatero_arquiteturaPHP00)

rectangle "Client Browser" {
    component "HTML Form" as Form
}

rectangle "Web Layer (CodeIgniter 2.1.3)" {
    component<<Controller>> "ctusuario" as C
    rectangle "CI Framework" {
        component<<Framework>> "CodeIgniter Core" as CI
        component<<Framework>> "Form Validation" as FV
        component<<Framework>> "Session" as SESS
        component<<Framework>> "View Loader" as VL
    }
}

rectangle "Model Layer" {
    component<<Model>> "UsuarioFacade" as Facade
    rectangle "Models/Entities" {
        component<<Entity>> "Usuario (usNome, usSalario)" as Ent
    }
    rectangle "Models/DAO" {
        component<<Model>> "GenericDAO" as DAO
        component<<Model>> "FactoryDAO" as FDAO
    }
    rectangle "Models/business" {
        component<<Model>> "UsuarioBusiness" as Bus
    }
}

rectangle "View Layer" {
    component<<View>> "salvar.php" as V1
    component<<View>> "welcome_message.php" as V2
}

rectangle "Persistence" {
    component<<Data>> "Doctrine ORM 2.3.2" as Doctrine
    database "MySQL contador" as DB
}

Form --> C : POST usNome/usSalario
C --> CI : get_instance()
C --> FV : validates
C --> SESS : flash data
C --> Facade : persistirUsuario()
C --> Bus : somaSalarioFuncionarios()
Facade --> Bus : delegates
Bus --> FDAO : getInstance()
FDAO --> DAO : getEntity()
Bus --> DAO : create/get entity
Facade --> Ent : domain object
DAO --> Doctrine : EntityManager
DAO --> DB : SQL
Ent --> DB : mapped fields
C --> V1 : returns HTML
V1 --> C : renders form
C --> V2 : welcome message
@enduml
"""

puml = PlantUML()
result = puml.render(diagram)
print(result)