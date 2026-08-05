package com.sistemas.model;
import jakarta.persistence.*;
import lombok.*;

@Entity
@Getter @Setter
@NoArgsConstructor @AllArgsConstructor
public class Exemplar {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(unique = true)
    private String numeroSerie;

    @Enumerated(EnumType.STRING)
    private StatusExemplar status;

    @ManyToOne
    @JoinColumn(name="livro_id")
    private Livro livro;
}
