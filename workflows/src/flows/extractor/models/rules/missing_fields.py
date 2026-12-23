from __future__ import annotations

from typing import Union, get_args, get_origin

from pydantic import BaseModel

from flows.extractor.models.business_context import BusinessContext


def _fields_for(model: BaseModel):
    return type(model).model_fields


def find_missing_fields(
    business_context: BusinessContext, prefix: str = ""
) -> list[str]:
    missing_fields: list[str] = []
    model_fields = _fields_for(business_context)

    for field_name, _field_info in model_fields.items():
        value = getattr(business_context, field_name, None)
        current_path = f"{prefix}.{field_name}" if prefix else field_name

        if value is None:
            annotation = model_fields[field_name].annotation
            origin = get_origin(annotation)
            if origin is Union:
                args = [a for a in get_args(annotation) if a is not type(None)]
                if args:
                    annotation = args[0]
            if isinstance(annotation, type) and issubclass(annotation, BaseModel):
                missing_fields.extend(
                    find_missing_fields(annotation(), current_path)
                )
            else:
                missing_fields.append(current_path)
        elif isinstance(value, BaseModel):
            missing_fields.extend(find_missing_fields(value, current_path))
        elif isinstance(value, list):
            for i, item in enumerate(value):
                if isinstance(item, BaseModel):
                    missing_fields.extend(
                        find_missing_fields(
                            item, prefix=f"{current_path}[{i}]"
                        )
                    )

    return missing_fields