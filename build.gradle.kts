plugins {
    kotlin("jvm") version "2.1.0"
}

sourceSets {
    main {
        kotlin.srcDir("src")
    }
}

tasks {
    wrapper {
        gradleVersion = "8.11.1"
    }

    register<JavaExec>("run") {
        group = "application"
        description = "Runs a solution specified by -PmainClass."
        classpath = sourceSets.main.get().runtimeClasspath
        mainClass.set(providers.gradleProperty("mainClass"))
    }
}
