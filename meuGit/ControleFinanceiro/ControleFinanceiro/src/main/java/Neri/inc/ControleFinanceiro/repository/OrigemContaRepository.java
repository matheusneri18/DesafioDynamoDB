package Neri.inc.ControleFinanceiro.repository;

import Neri.inc.ControleFinanceiro.entity.OrigemConta;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface OrigemContaRepository extends JpaRepository<OrigemConta, Long>{
}
