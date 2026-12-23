routeflow: Application, TariffBook, QuoteService, BookingStore, BookingService, ReceiptService и DispatchService
confirm → quote → store.add → receipt и dispatch.lane
хранилище в памяти процесса (BookingStore._items), без БД и внешних сетевых вызовов
кэш без учёта service, пересчёт суммы в ReceiptService.receipt() вместо фиксации при подтверждении, отсутствие инвалидации при update(), отсутствие потоковой логики для priority