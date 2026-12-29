from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelSteamchartsTrendingResponseDoc = TypedDict('ModelSteamchartsTrendingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamchartsTrendingResult],
    'msg': NotRequired[str],
}, total=False)

ModelSteamchartsTrendingResult = TypedDict('ModelSteamchartsTrendingResult', {
    'top_records': NotRequired[list[ModelSteamchartsRecordGame]],
    'trending': NotRequired[list[ModelSteamchartsTrendingGame]],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSteamchartsTrendingGame = TypedDict('ModelSteamchartsTrendingGame', {
    'app_id': NotRequired[int],
    'change_24h_percent': NotRequired[float],
    'current_players': NotRequired[int],
    'last_48_hours': NotRequired[list[ModelSteamchartsSample]],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSteamchartsSample = TypedDict('ModelSteamchartsSample', {
    'players': NotRequired[int],
    'time': NotRequired[str],
}, total=False)

ModelSteamchartsRecordGame = TypedDict('ModelSteamchartsRecordGame', {
    'app_id': NotRequired[int],
    'last_48_hours': NotRequired[list[ModelSteamchartsSample]],
    'name': NotRequired[str],
    'peak_month': NotRequired[str],
    'peak_players': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelSteamchartsTopResponseDoc = TypedDict('ModelSteamchartsTopResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamchartsTopResult],
    'msg': NotRequired[str],
}, total=False)

ModelSteamchartsTopResult = TypedDict('ModelSteamchartsTopResult', {
    'count': NotRequired[int],
    'has_next': NotRequired[bool],
    'items': NotRequired[list[ModelSteamchartsTopGame]],
    'page': NotRequired[int],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSteamchartsTopGame = TypedDict('ModelSteamchartsTopGame', {
    'app_id': NotRequired[int],
    'current_players': NotRequired[int],
    'daily_hours_played': NotRequired[list[ModelSteamchartsDailyHours]],
    'hours_played_30d': NotRequired[int],
    'name': NotRequired[str],
    'peak_players_30d': NotRequired[int],
    'rank': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelSteamchartsDailyHours = TypedDict('ModelSteamchartsDailyHours', {
    'date': NotRequired[str],
    'hours': NotRequired[int],
}, total=False)

ModelSteamchartsSearchResponseDoc = TypedDict('ModelSteamchartsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamchartsSearchResult],
    'msg': NotRequired[str],
}, total=False)

ModelSteamchartsSearchResult = TypedDict('ModelSteamchartsSearchResult', {
    'count': NotRequired[int],
    'items': NotRequired[list[ModelSteamchartsSearchGame]],
    'query': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSteamchartsSearchGame = TypedDict('ModelSteamchartsSearchGame', {
    'app_id': NotRequired[int],
    'average_players_30d': NotRequired[float],
    'current_players': NotRequired[int],
    'gain_30d': NotRequired[float],
    'gain_30d_percent': NotRequired[float],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSteamchartsHistoryResponseDoc = TypedDict('ModelSteamchartsHistoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamchartsHistoryResult],
    'msg': NotRequired[str],
}, total=False)

ModelSteamchartsHistoryResult = TypedDict('ModelSteamchartsHistoryResult', {
    'app_id': NotRequired[int],
    'count': NotRequired[int],
    'from': NotRequired[str],
    'points': NotRequired[list[ModelSteamchartsHistoryPoint]],
    'resolutions': NotRequired[dict[str, int]],
    'to': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSteamchartsHistoryPoint = TypedDict('ModelSteamchartsHistoryPoint', {
    'players': NotRequired[int],
    'resolution': NotRequired[Literal['month', 'day', 'hour']],
    'time': NotRequired[str],
}, total=False)

ModelSteamchartsAppResponseDoc = TypedDict('ModelSteamchartsAppResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSteamchartsAppResult],
    'msg': NotRequired[str],
}, total=False)

ModelSteamchartsAppResult = TypedDict('ModelSteamchartsAppResult', {
    'app_id': NotRequired[int],
    'current_players': NotRequired[int],
    'image_url': NotRequired[str],
    'last_30_days': NotRequired[ModelSteamchartsStats],
    'months': NotRequired[list[ModelSteamchartsMonth]],
    'months_count': NotRequired[int],
    'name': NotRequired[str],
    'peak_24h': NotRequired[int],
    'peak_all_time': NotRequired[int],
    'sampled_at': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelSteamchartsMonth = TypedDict('ModelSteamchartsMonth', {
    'average_players': NotRequired[float],
    'gain': NotRequired[float],
    'gain_percent': NotRequired[float],
    'month': NotRequired[str],
    'peak_players': NotRequired[int],
}, total=False)

ModelSteamchartsStats = TypedDict('ModelSteamchartsStats', {
    'average_players': NotRequired[float],
    'gain': NotRequired[float],
    'gain_percent': NotRequired[float],
    'peak_players': NotRequired[int],
}, total=False)

SteamchartsAppResponse = ModelSteamchartsAppResponseDoc
SteamchartsAppParams = TypedDict('SteamchartsAppParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'appid': Required[str],
}, total=False)

SteamchartsAppHistoryResponse = ModelSteamchartsHistoryResponseDoc
SteamchartsAppHistoryParams = TypedDict('SteamchartsAppHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'appid': Required[str],
}, total=False)

SteamchartsSearchResponse = ModelSteamchartsSearchResponseDoc
SteamchartsSearchParams = TypedDict('SteamchartsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

SteamchartsTopResponse = ModelSteamchartsTopResponseDoc
SteamchartsTopParams = TypedDict('SteamchartsTopParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
}, total=False)

SteamchartsTrendingResponse = ModelSteamchartsTrendingResponseDoc
SteamchartsTrendingParams = TypedDict('SteamchartsTrendingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class SteamchartsGroup:
    @overload
    def app(self, **params: Unpack[SteamchartsAppStreamParams]) -> BinaryIO: ...
    @overload
    def app(self, **params: Unpack[SteamchartsAppTextResponseParams]) -> str: ...
    @overload
    def app(self, **params: Unpack[SteamchartsAppDefaultParams]) -> SteamchartsAppResponse: ...
    @overload
    def app_history(self, **params: Unpack[SteamchartsAppHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def app_history(self, **params: Unpack[SteamchartsAppHistoryTextResponseParams]) -> str: ...
    @overload
    def app_history(self, **params: Unpack[SteamchartsAppHistoryDefaultParams]) -> SteamchartsAppHistoryResponse: ...
    @overload
    def search(self, **params: Unpack[SteamchartsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SteamchartsSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SteamchartsSearchDefaultParams]) -> SteamchartsSearchResponse: ...
    @overload
    def top(self, **params: Unpack[SteamchartsTopStreamParams]) -> BinaryIO: ...
    @overload
    def top(self, **params: Unpack[SteamchartsTopTextResponseParams]) -> str: ...
    @overload
    def top(self, **params: Unpack[SteamchartsTopDefaultParams]) -> SteamchartsTopResponse: ...
    @overload
    def trending(self, **params: Unpack[SteamchartsTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[SteamchartsTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[SteamchartsTrendingDefaultParams]) -> SteamchartsTrendingResponse: ...

OperationId = Literal[
    'steamcharts-app',
    'steamcharts-app-history',
    'steamcharts-search',
    'steamcharts-top',
    'steamcharts-trending',
]

class CrawloraClient:
    steamcharts: SteamchartsGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steamcharts-app'],
        params: SteamchartsAppParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamchartsAppResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steamcharts-app-history'],
        params: SteamchartsAppHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamchartsAppHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steamcharts-search'],
        params: SteamchartsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamchartsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steamcharts-top'],
        params: SteamchartsTopParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamchartsTopResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['steamcharts-trending'],
        params: SteamchartsTrendingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamchartsTrendingResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['steamcharts-app'],
        params: SteamchartsAppParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamchartsAppResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steamcharts-app-history'],
        params: SteamchartsAppHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamchartsAppHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steamcharts-search'],
        params: SteamchartsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamchartsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steamcharts-top'],
        params: SteamchartsTopParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamchartsTopResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['steamcharts-trending'],
        params: SteamchartsTrendingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SteamchartsTrendingResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class SteamChartsClient(CrawloraClient):
    def __enter__(self) -> SteamChartsClient: ...
    @overload
    def app(self, **params: Unpack[SteamchartsAppStreamParams]) -> BinaryIO: ...
    @overload
    def app(self, **params: Unpack[SteamchartsAppTextResponseParams]) -> str: ...
    @overload
    def app(self, **params: Unpack[SteamchartsAppDefaultParams]) -> SteamchartsAppResponse: ...
    @overload
    def app_history(self, **params: Unpack[SteamchartsAppHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def app_history(self, **params: Unpack[SteamchartsAppHistoryTextResponseParams]) -> str: ...
    @overload
    def app_history(self, **params: Unpack[SteamchartsAppHistoryDefaultParams]) -> SteamchartsAppHistoryResponse: ...
    @overload
    def search(self, **params: Unpack[SteamchartsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[SteamchartsSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[SteamchartsSearchDefaultParams]) -> SteamchartsSearchResponse: ...
    @overload
    def top(self, **params: Unpack[SteamchartsTopStreamParams]) -> BinaryIO: ...
    @overload
    def top(self, **params: Unpack[SteamchartsTopTextResponseParams]) -> str: ...
    @overload
    def top(self, **params: Unpack[SteamchartsTopDefaultParams]) -> SteamchartsTopResponse: ...
    @overload
    def trending(self, **params: Unpack[SteamchartsTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[SteamchartsTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[SteamchartsTrendingDefaultParams]) -> SteamchartsTrendingResponse: ...

class AsyncSteamChartsClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSteamChartsClient: ...
    steamcharts: _AsyncSteamchartsGroup
    @overload
    async def app(self, **params: Unpack[SteamchartsAppStreamParams]) -> BinaryIO: ...
    @overload
    async def app(self, **params: Unpack[SteamchartsAppTextResponseParams]) -> str: ...
    @overload
    async def app(self, **params: Unpack[SteamchartsAppDefaultParams]) -> SteamchartsAppResponse: ...
    @overload
    async def app_history(self, **params: Unpack[SteamchartsAppHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def app_history(self, **params: Unpack[SteamchartsAppHistoryTextResponseParams]) -> str: ...
    @overload
    async def app_history(self, **params: Unpack[SteamchartsAppHistoryDefaultParams]) -> SteamchartsAppHistoryResponse: ...
    @overload
    async def search(self, **params: Unpack[SteamchartsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SteamchartsSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SteamchartsSearchDefaultParams]) -> SteamchartsSearchResponse: ...
    @overload
    async def top(self, **params: Unpack[SteamchartsTopStreamParams]) -> BinaryIO: ...
    @overload
    async def top(self, **params: Unpack[SteamchartsTopTextResponseParams]) -> str: ...
    @overload
    async def top(self, **params: Unpack[SteamchartsTopDefaultParams]) -> SteamchartsTopResponse: ...
    @overload
    async def trending(self, **params: Unpack[SteamchartsTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[SteamchartsTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[SteamchartsTrendingDefaultParams]) -> SteamchartsTrendingResponse: ...

class _AsyncSteamchartsGroup:
    @overload
    async def app(self, **params: Unpack[SteamchartsAppStreamParams]) -> BinaryIO: ...
    @overload
    async def app(self, **params: Unpack[SteamchartsAppTextResponseParams]) -> str: ...
    @overload
    async def app(self, **params: Unpack[SteamchartsAppDefaultParams]) -> SteamchartsAppResponse: ...
    @overload
    async def app_history(self, **params: Unpack[SteamchartsAppHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def app_history(self, **params: Unpack[SteamchartsAppHistoryTextResponseParams]) -> str: ...
    @overload
    async def app_history(self, **params: Unpack[SteamchartsAppHistoryDefaultParams]) -> SteamchartsAppHistoryResponse: ...
    @overload
    async def search(self, **params: Unpack[SteamchartsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[SteamchartsSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[SteamchartsSearchDefaultParams]) -> SteamchartsSearchResponse: ...
    @overload
    async def top(self, **params: Unpack[SteamchartsTopStreamParams]) -> BinaryIO: ...
    @overload
    async def top(self, **params: Unpack[SteamchartsTopTextResponseParams]) -> str: ...
    @overload
    async def top(self, **params: Unpack[SteamchartsTopDefaultParams]) -> SteamchartsTopResponse: ...
    @overload
    async def trending(self, **params: Unpack[SteamchartsTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[SteamchartsTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[SteamchartsTrendingDefaultParams]) -> SteamchartsTrendingResponse: ...

SteamchartsAppDefaultParams = TypedDict('SteamchartsAppDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'appid': Required[str],
}, total=False)

SteamchartsAppTextResponseParams = TypedDict('SteamchartsAppTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'appid': Required[str],
}, total=False)

SteamchartsAppStreamParams = TypedDict('SteamchartsAppStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'appid': Required[str],
}, total=False)

SteamchartsAppHistoryDefaultParams = TypedDict('SteamchartsAppHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'appid': Required[str],
}, total=False)

SteamchartsAppHistoryTextResponseParams = TypedDict('SteamchartsAppHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'appid': Required[str],
}, total=False)

SteamchartsAppHistoryStreamParams = TypedDict('SteamchartsAppHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'appid': Required[str],
}, total=False)

SteamchartsSearchDefaultParams = TypedDict('SteamchartsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

SteamchartsSearchTextResponseParams = TypedDict('SteamchartsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

SteamchartsSearchStreamParams = TypedDict('SteamchartsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

SteamchartsTopDefaultParams = TypedDict('SteamchartsTopDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
}, total=False)

SteamchartsTopTextResponseParams = TypedDict('SteamchartsTopTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
}, total=False)

SteamchartsTopStreamParams = TypedDict('SteamchartsTopStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
}, total=False)

SteamchartsTrendingDefaultParams = TypedDict('SteamchartsTrendingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SteamchartsTrendingTextResponseParams = TypedDict('SteamchartsTrendingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SteamchartsTrendingStreamParams = TypedDict('SteamchartsTrendingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
