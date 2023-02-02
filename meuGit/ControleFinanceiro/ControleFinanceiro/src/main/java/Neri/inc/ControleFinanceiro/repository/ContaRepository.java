package Neri.inc.ControleFinanceiro.repository;

import Neri.inc.ControleFinanceiro.entity.Conta;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface ContaRepository extends JpaRepository<Conta, Long> {
}
