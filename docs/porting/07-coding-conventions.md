# C# 코딩 컨벤션

## 1. 기본 원칙

SeleniumBase.NET의 모든 C# 코드는 Microsoft 공식 C# 코딩 컨벤션 및 .NET 설계 지침을 기반으로 작성한다.

| 참고 문서 | 링크 |
|---|---|
| C# Coding Conventions | [Microsoft Learn](https://learn.microsoft.com/ko-kr/dotnet/csharp/fundamentals/coding-style/coding-conventions) |
| Identifier Naming Rules | [Microsoft Learn](https://learn.microsoft.com/ko-kr/dotnet/csharp/fundamentals/coding-style/identifier-names) |
| Naming Guidelines | [Microsoft Learn](https://learn.microsoft.com/ko-kr/dotnet/standard/design-guidelines/naming-guidelines) |
| Framework Design Guidelines | [Microsoft Learn](https://learn.microsoft.com/ko-kr/dotnet/standard/design-guidelines/) |
| Asynchronous Programming | [Microsoft Learn](https://learn.microsoft.com/ko-kr/dotnet/csharp/asynchronous-programming/) |

### 자동 검사와 코드 검토

[dotnet/.editorconfig](../../dotnet/.editorconfig)는 `dotnet/` 아래의 C# 파일에 적용된다. 솔루션을 복원한 뒤 `dotnet/`에서 `dotnet format SeleniumBase.NET.sln --no-restore --verify-no-changes`로 파일을 수정하지 않고 검사한다.

| 구분 | 검사 내용 | 확인 방법 |
|---|---|---|
| 서식 | 들여쓰기, 중괄호 위치, 줄바꿈 | `IDE0055` 경고 |
| 명명 | 대소문자, 인터페이스와 필드 접두사, `async` 메서드의 `Async` 접미사 | `IDE1006` 경고 |
| 권장 스타일 | 파일 범위 네임스페이스, 접근 제한자, `var`, `readonly`, 기본 자료형, 불필요한 `this.` | 편집기 제안. 위 명령의 기본 검사 수준은 경고 이상이다. |
| 의미와 동작 | 메서드 책임, 테스트 이름의 의미, 취소 처리, 자원 소유권 | 코드 검토와 테스트 |

공통 빌드 설정에서 `EnforceCodeStyleInBuild`를 활성화하지 않았으므로 Release 빌드와 스타일 검사를 각각 수행한다.

## 2. 명명 규칙

| 대상 | 규칙 | 예시 |
|---|---|---|
| Namespace | PascalCase | `SeleniumBase.Core` |
| Class | PascalCase | `ChromeSession` |
| Interface | I + PascalCase | `IBrowserSession` |
| Struct | PascalCase | `ElementPosition` |
| Record | PascalCase | `BrowserOptions` |
| Enum | PascalCase | `BrowserMode` |
| Enum Member | PascalCase | `PureCdp` |
| Method | PascalCase | `GetElement` |
| Async Method | PascalCase + Async | `GetElementAsync` |
| Property | PascalCase | `CurrentUrl` |
| Event | PascalCase | `PageLoaded` |
| Parameter | camelCase | `elementSelector` |
| Local Variable | camelCase | `currentUrl` |
| Private Instance Field | `_camelCase` | `_browserSession` |
| Private Static Field | `s_camelCase` | `s_defaultTimeout` |
| Constant | PascalCase | `DefaultTimeout` |
| Generic Type Parameter | T + PascalCase | `TResult` |

일반 메서드의 `Async` 접미사 자동 검사는 `async` 한정자가 있는 경우에 적용된다. `async` 없이 `Task`를 반환하는 메서드의 이름은 코드 검토에서 확인한다.

`dotnet/tests/` 아래에서는 비동기 테스트도 [테스트 메서드 명명 규칙](09-development-guidelines.md#테스트-메서드-명명-규칙)을 따른다. 자동 검사는 밑줄로 구분한 각 단어의 대소문자를 확인한다. 세 부분이 대상 메서드, 조건, 기대 결과를 표현하는지는 코드 검토에서 확인한다.

### 약어 사용 규칙

| 원본 | 권장 | 지양 |
|---|---|---|
| CDP | `CdpClient` | `CDPClient` |
| UC | `UCMode` | `UcMode` |
| HTML | `HtmlContent` | `HTMLContent` |
| URL | `CurrentUrl` | `CurrentURL` |
| HTTP | `HttpClient` | `HTTPClient` |
| JSON | `JsonSerializer` | `JSONSerializer` |

## 3. 코드 스타일

- 들여쓰기는 공백 4칸을 사용한다.
- 중괄호는 Allman 스타일을 사용한다.
- 한 줄에는 하나의 명령문을 작성한다.
- 한 파일에는 하나의 주요 공개 타입을 정의한다.
- 파일명은 주요 타입명과 일치시킨다.
- 파일 범위 네임스페이스를 우선 사용한다.
- 접근 제한자를 명시적으로 작성한다.
- 불필요한 `this.` 사용을 지양한다.
- 타입이 명확한 경우 `var`를 사용한다.
- `System.String`, `System.Int32`보다 `string`, `int`를 사용한다.
- 문자열 조합에는 문자열 보간을 우선 사용한다.
- 변경되지 않는 필드는 `readonly`로 선언한다.
- 매직 넘버와 하드코딩된 설정값을 최소화한다.
- Nullable Reference Types를 활성화한다.

언어 기능을 사용할 때는 [멀티 타기팅 및 호환성 정책](10-compatibility.md)을 준수한다.

## 4. 메서드 작성 규칙

- 하나의 메서드는 하나의 명확한 책임을 갖는다.
- 메서드 이름은 동사 또는 동사구를 사용한다.
- Boolean 속성에는 `Is`, `Has`, `Can`, `Should` 등의 접두사를 적절히 사용한다.
- 매개변수가 지나치게 많아지면 Options 클래스로 분리한다.
- 중첩이 깊어지는 경우 조기 반환을 활용한다.
- 사용하지 않는 매개변수와 불필요한 오버로드를 생성하지 않는다.

## 5. 비동기 프로그래밍

- I/O 작업은 비동기 API를 우선 사용한다.
- 비동기 메서드에는 `Async` 접미사를 사용한다.
- 기본 반환 형식은 `Task` 또는 `Task<T>`를 사용한다.
- 이벤트 핸들러를 제외한 `async void` 사용을 금지한다.
- `.Result`, `.Wait()` 등 동기식 대기를 지양한다.
- 취소 가능한 작업에 `CancellationToken`을 지원한다.
- `CancellationToken`은 마지막 매개변수에 배치한다.
- 라이브러리 내부에서는 필요한 경우 `ConfigureAwait(false)`를 사용한다.
- `Thread.Sleep()`보다 조건 기반 비동기 대기를 우선한다.
- 동기식 Selenium API를 무조건 `Task.Run()`으로 감싸지 않는다.

## 6. 예외 처리

- 빈 `catch` 블록을 사용하지 않는다.
- 처리 가능한 구체적인 예외를 우선 처리한다.
- 예외를 다시 발생시킬 때 `throw;`를 사용한다.
- 예외를 변환하는 경우 원본 예외를 `InnerException`으로 보존한다.
- 작업 취소와 시간 초과를 구분한다.
- 예외 메시지에는 문제 해결에 필요한 정보를 포함한다.
- 민감한 정보를 예외 메시지에 포함하지 않는다.

## 7. 자원 관리

- 자원 소유권을 명확히 정의한다.
- 필요한 경우 `IDisposable` 또는 `IAsyncDisposable`을 구현한다.
- `using` 또는 `await using`을 활용한다.
- 브라우저 종료 시 관련 연결과 이벤트 구독을 정리한다.
- 반복적인 Dispose 호출에도 안전하도록 구현한다.

## 8. 주석 및 문서화

- 식별자는 영어로 작성한다.
- 주석과 XML 문서 주석은 한국어로 작성한다.
- 공개 API에는 XML 문서 주석을 작성한다.
- 복잡한 구현에는 설계 의도와 기술적 제약사항을 설명한다.
- 코드 변경 시 관련 주석을 함께 갱신한다.

### 작성 예시

다음은 향후 브라우저 세션 API를 가정한 문서 주석 예시다. `netstandard2.0`에서 `IAsyncDisposable`을 사용하려면 [호환 패키지](10-compatibility.md#5-주요-api-호환성)를 검토한다.

```csharp
namespace SeleniumBase.Abstractions;

/// <summary>
/// 브라우저 세션의 기본 동작을 정의합니다.
/// </summary>
public interface IBrowserSession : IAsyncDisposable
{
    /// <summary>
    /// 브라우저 연결 여부를 가져옵니다.
    /// </summary>
    bool IsConnected { get; }

    /// <summary>
    /// 지정된 URL로 이동합니다.
    /// </summary>
    /// <param name="url">이동할 URL입니다.</param>
    /// <param name="cancellationToken">작업 취소 토큰입니다.</param>
    Task NavigateAsync(
        string url,
        CancellationToken cancellationToken = default);

    /// <summary>
    /// 지정된 요소의 텍스트를 가져옵니다.
    /// </summary>
    /// <param name="selector">요소 선택자입니다.</param>
    /// <param name="cancellationToken">작업 취소 토큰입니다.</param>
    /// <returns>요소의 텍스트입니다.</returns>
    Task<string> GetTextAsync(
        string selector,
        CancellationToken cancellationToken = default);
}
```
