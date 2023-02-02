package Neri.inc.ControleFinanceiro.repository;

import Neri.inc.ControleFinanceiro.entity.Lancamento;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface LancamentoRepository extends JpaRepository<Lancamento, Long> {
}
