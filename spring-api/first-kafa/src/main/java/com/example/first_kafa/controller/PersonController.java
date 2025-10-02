package com.example.first_kafa.controller;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.web.bind.annotation.*;

import com.example.first_kafa.model.Person;

@RestController
@RequestMapping("/persons")
public class PersonController {

    @Autowired
    private KafkaTemplate<String, Person> kafkaTemplate;

    private static final String TOPIC = "person-topic";

    @PostMapping
    public String createPerson(@RequestBody Person person) {
        kafkaTemplate.send(TOPIC, person.getEmail(), person);
        return "Pessoa cadastrada e mensagem enviada ao Kafka!";
    }    
}
