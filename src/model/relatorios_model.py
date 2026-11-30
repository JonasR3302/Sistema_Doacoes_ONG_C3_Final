"""Relatórios construídos com aggregation pipeline nativo do MongoDB."""
from decimal import Decimal

from src.model import database


class RelatoriosModel:
    @staticmethod
    def doacoes_por_doador():
        # Equivalente MongoDB do SUM + GROUP BY, incluindo doadores sem doações.
        pipeline = [
            {"$lookup": {"from": "doacao", "localField": "_id",
                         "foreignField": "id_doador", "as": "doacoes"}},
            {"$unwind": {"path": "$doacoes", "preserveNullAndEmptyArrays": True}},
            {"$group": {"_id": {"id": "$_id", "nome": "$nome"},
                        "quantidade": {"$sum": {"$cond": [
                            {"$ifNull": ["$doacoes._id", False]}, 1, 0]}},
                        "total": {"$sum": {"$ifNull": [
                            "$doacoes.valor", database.decimal128("0")]}}}},
            {"$sort": {"_id.id": 1}}
        ]
        return [(r["_id"]["id"], r["_id"]["nome"], r["quantidade"],
                 database.decimal_ou_zero(r["total"]))
                for r in database.colecao("doador").aggregate(pipeline)]

    @staticmethod
    def historico_doacoes():
        # Junção real de TRÊS coleções por $lookup (equivalente a JOIN).
        pipeline = [
            {"$lookup": {"from": "doador", "localField": "id_doador",
                         "foreignField": "_id", "as": "doador"}},
            {"$lookup": {"from": "campanha", "localField": "id_campanha",
                         "foreignField": "_id", "as": "campanha"}},
            {"$unwind": "$doador"},
            {"$unwind": "$campanha"},
            {"$sort": {"data_doacao": -1, "_id": -1}}
        ]
        return [(d["_id"], d["doador"]["nome"], d["campanha"]["nome"],
                 database.decimal(d["valor"]), d["data_doacao"], d.get("descricao"))
                for d in database.colecao("doacao").aggregate(pipeline)]

    @staticmethod
    def arrecadacao_por_campanha():
        pipeline = [
            {"$lookup": {"from": "doacao", "localField": "_id",
                         "foreignField": "id_campanha", "as": "doacoes"}},
            {"$unwind": {"path": "$doacoes", "preserveNullAndEmptyArrays": True}},
            {"$group": {"_id": {"id": "$_id", "nome": "$nome",
                                  "meta": "$meta_valor"},
                        "quantidade": {"$sum": {"$cond": [
                            {"$ifNull": ["$doacoes._id", False]}, 1, 0]}},
                        "total": {"$sum": {"$ifNull": [
                            "$doacoes.valor", database.decimal128("0")]}}}},
            {"$sort": {"_id.id": 1}}
        ]
        registros = database.colecao("campanha").aggregate(pipeline)
        saida = []
        for r in registros:
            meta = database.decimal(r["_id"]["meta"])
            total = database.decimal_ou_zero(r["total"])
            percentual = (total / meta * 100).quantize(Decimal("0.01"))
            saida.append((r["_id"]["id"], r["_id"]["nome"], meta,
                          r["quantidade"], total, percentual))
        return saida
